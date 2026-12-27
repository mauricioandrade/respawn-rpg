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

var _move_index: int = 0
# Quem acabou de perder a vez não perde a seguinte, senão nunca mais agiria.
var _just_skipped: bool = false


func _init(enemy_data: EnemyData, life_multiplier: float) -> void:
	super(enemy_data.life * life_multiplier)
	data = enemy_data


## O golpe que ele vai usar neste turno, já visível para o jogador.
func intent() -> EnemyMoveData:
	return data.moves[_move_index]


func move_by_id(id: StringName) -> EnemyMoveData:
	for move: EnemyMoveData in data.moves:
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


func hit_multiplier() -> float:
	var value: float = 1.0
	for curse: ActiveCurse in curses:
		value *= pow(curse.data.hit_multiplier, curse.strength)
	return value


func has_curse(status: StringName) -> bool:
	return curses.any(func(curse: ActiveCurse) -> bool: return curse.data.status == status)


## Devolve true se a maldição é nova. A que ele já tem só recomeça a contar.
func add_curse(curse_data: CurseData, strength: float = 1.0) -> bool:
	for curse: ActiveCurse in curses:
		if curse.data.status == curse_data.status:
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
	if broken_turns_left == 0:
		return false
	broken_turns_left -= 1
	return broken_turns_left == 0


func advance_intent() -> void:
	_move_index = (_move_index + 1) % data.moves.size()
	_just_skipped = false


func can_be_blocked() -> bool:
	return blocked == SkillData.IntentEffect.NONE and not _just_skipped


## Passa a vez sem agir. O golpe adiado continua sendo o próximo.
func skip_turn() -> void:
	if blocked == SkillData.IntentEffect.CANCEL:
		advance_intent()
	blocked = SkillData.IntentEffect.NONE
	_just_skipped = true
