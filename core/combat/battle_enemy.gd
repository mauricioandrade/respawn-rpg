class_name BattleEnemy
extends Combatant
## Estado de um inimigo durante a batalha.

var data: EnemyData

## O que fizeram com o golpe anunciado neste turno.
var blocked: SkillData.IntentEffect = SkillData.IntentEffect.NONE

## Marcas que o herói acumulou nele.
var marks: int = 0
var curses: Array[ActiveCurse] = []

## Turnos que faltam para a couraça voltar. 0: está inteira.
var broken_turns_left: int = 0

## Vida que falta ele perder para a magia anunciada falhar. 0: não está preparando nenhuma.
var concentration: float = 0.0
var phase: int = 0
## No fundo do óleo: ninguém o acerta e o fogo de cima não o queima.
var is_submerged: bool = false
var rally_multiplier: float = 1.0
var rally_turns_left: int = 0

## Já ficou com um estado que o herói deveria ter gasto.
var was_spared: bool = false
## Estados que já serviram para um golpe e ainda valem mais um, mais fraco.
var worn_statuses: Array[StringName] = []

var _move_index: int = 0
var _uses: Dictionary[StringName, int] = {}
# Quem acabou de perder a vez não perde a seguinte, senão nunca mais agiria.
var _just_skipped: bool = false
var _has_talked: bool = false


func _init(enemy_data: EnemyData, life_multiplier: float) -> void:
	super(enemy_data.life * life_multiplier)
	data = enemy_data


## O golpe que ele vai usar neste turno, já visível para o jogador.
func intent() -> EnemyMoveData:
	return _moves()[_move_index]


func move_by_id(id: StringName) -> EnemyMoveData:
	var known: Array[EnemyMoveData] = data.moves.duplicate()
	for each: EnemyPhaseData in data.phases:
		known.append_array(each.moves)
	for move: EnemyMoveData in known:
		if move.id == id:
			return move
	if data.extra_move != null and data.extra_move.id == id:
		return data.extra_move
	return null


func defense() -> float:
	var value: float = data.broken_defense if broken_turns_left > 0 else data.defense
	for curse: ActiveCurse in curses:
		value *= curse.data.defense_multiplier
	return value


func taken_multiplier() -> float:
	var value: float = 1.0
	for curse: ActiveCurse in curses:
		value *= curse.data.taken_multiplier
	return value


func keeps_marks() -> bool:
	return curses.any(func(curse: ActiveCurse) -> bool: return curse.data.keeps_marks)


func hit_multiplier() -> float:
	var value: float = rally_multiplier
	for curse: ActiveCurse in curses:
		value *= pow(curse.data.hit_multiplier, curse.strength)
	return value


## A maldição que impede cura, reforço e couraça. null: nada impede.
func recovery_blocker() -> CurseData:
	for curse: ActiveCurse in curses:
		if curse.data.blocks_recovery:
			return curse.data
	return null


func has_curse(status: StringName) -> bool:
	return curses.any(func(curse: ActiveCurse) -> bool: return curse.data.status == status)


## Devolve true se a maldição é nova. A que ele já tem só recomeça a contar.
func add_curse(curse_data: CurseData, strength: float = 1.0) -> bool:
	for curse: ActiveCurse in curses:
		if curse.data.status == curse_data.status:
			# Duas habilidades podem deixar o mesmo estado: não somam, e vale a última.
			curse.data = curse_data
			curse.turns_left = curse_data.turns
			curse.strength = maxf(curse.strength, strength)
			return false
	curses.append(ActiveCurse.new(curse_data, strength))
	return true


## Depois do golpe: tira e devolve as maldições que só valiam até ele bater.
func take_hit_curses() -> Array[ActiveCurse]:
	var ended: Array[ActiveCurse] = curses.filter(func(curse: ActiveCurse) -> bool: return curse.lasts_until_hit())
	curses = curses.filter(func(curse: ActiveCurse) -> bool: return not curse.lasts_until_hit())
	return ended


## Fim do turno: tira e devolve as que acabaram.
func age_curses() -> Array[ActiveCurse]:
	var ended: Array[ActiveCurse] = []
	for curse: ActiveCurse in curses:
		if not curse.lasts_until_hit():
			curse.turns_left -= 1
			if curse.turns_left <= 0:
				ended.append(curse)
	curses = curses.filter(func(curse: ActiveCurse) -> bool: return curse not in ended)
	return ended


## Devolve true se a couraça estava inteira e quebrou agora.
func break_shell(status: StringName) -> bool:
	if data.shell_breaker == &"" or status != data.shell_breaker:
		return false
	var was_whole: bool = broken_turns_left == 0
	broken_turns_left = data.broken_turns
	return was_whole


## Fim do turno. Devolve true se a couraça voltou agora.
func regrow_shell() -> bool:
	if broken_turns_left == 0 or recovery_blocker() != null:
		return false
	broken_turns_left -= 1
	return broken_turns_left == 0


func advance_intent() -> void:
	_move_index = (_move_index + 1) % _moves().size()
	_just_skipped = false


func can_be_blocked() -> bool:
	return blocked == SkillData.IntentEffect.NONE and not _just_skipped and not is_submerged


func ban() -> EnemyPhaseData.Ban:
	return data.phases[phase].ban if not data.phases.is_empty() else EnemyPhaseData.Ban.NONE


## Vai para a etapa que a vida atual pede. Devolve true se mudou.
func advance_phase() -> bool:
	# Mergulhado, ele ainda deve o golpe da subida.
	if is_submerged:
		return false
	var wanted: int = phase
	while wanted + 1 < data.phases.size() and life <= max_life * data.phases[wanted + 1].life_ratio:
		wanted += 1
	if wanted == phase:
		return false
	phase = wanted
	_move_index = 0
	return true


## Chegou à hora da conversa? Só devolve true uma vez por luta, e nunca do fundo do óleo.
func starts_talk() -> bool:
	if _has_talked or data.talk == null or is_submerged or life > max_life * data.talk_life:
		return false
	_has_talked = true
	return true


## O fogo pegou em cima dele: sobe tonto e perde o golpe que preparava.
func surface_stunned() -> void:
	is_submerged = false
	concentration = 0.0
	blocked = SkillData.IntentEffect.CANCEL


## Começa a preparar a magia anunciada. Quem acabou de perder a vez não se deixa interromper.
func focus() -> void:
	concentration = max_life * intent().concentration if can_be_blocked() else 0.0


## Quantas vezes ele já usou este golpe, e registra mais uma.
func count_use(move: EnemyMoveData) -> int:
	var used: int = _uses.get(move.id, 0)
	_uses[move.id] = used + 1
	return used


func used_moves() -> Array[StringName]:
	return _uses.keys()


func rally(multiplier: float, turns: int) -> void:
	rally_multiplier = maxf(rally_multiplier, multiplier)
	rally_turns_left = maxi(rally_turns_left, turns)


## Fim do turno. Devolve true se o reforço acabou agora.
func age_rally() -> bool:
	if rally_turns_left == 0:
		return false
	rally_turns_left -= 1
	if rally_turns_left == 0:
		rally_multiplier = 1.0
	return rally_turns_left == 0


## Passa a vez sem agir. O golpe adiado continua sendo o próximo.
func skip_turn() -> void:
	if blocked == SkillData.IntentEffect.CANCEL:
		advance_intent()
	blocked = SkillData.IntentEffect.NONE
	_just_skipped = true


func _moves() -> Array[EnemyMoveData]:
	return data.phases[phase].moves if not data.phases.is_empty() else data.moves
