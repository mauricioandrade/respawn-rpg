class_name BattleScene
extends Node3D
## Monta a luta pedida em GameState.battle, passa as escolhas para as regras de core/
## e anima, em ordem, os eventos que elas devolvem.

const DEFAULT_MODE: ModeData = preload("res://data/modes/aventura.tres")
const DEFAULT_ENEMY: EnemyData = preload("res://data/enemies/gosma_de_musgo.tres")
const DEFAULT_ROOM: String = "res://scenes/world/room_1a.tscn"
const CONFIG: CombatConfig = preload("res://data/combat_config.tres")
const CHATTER: ChatterConfig = preload("res://data/chatter_config.tres")
const LESSONS: BattleLessons = preload("res://data/battle_lessons.tres")
const DIALOGUE_UI: PackedScene = preload("res://scenes/ui/dialogue_ui.tscn")
## Marca no progresso as conversas que já aconteceram, para a revanche não repetir.
const TALKED: String = "fala_%s"
const SCOLDS: ScoldData = preload("res://data/god/broncas.tres")

const AREA_PACE: float = 0.3
## Velocidade dos golpes com a luta acelerada nas opções.
const FAST_SPEED: float = 2.0
## Tempo a mais para ler cada letra do que o chefe grita.
const READING_PACE: float = 0.02

## Folga a partir da qual o inimigo ocupa a tela toda. Se luta sozinho, a placa dele vai para o lado.
const GIANT_BULK: float = 1.9
## O balão fica acima do cabelo e do boné.
const BALLOON_LIFT := Vector3(0.0, 0.55, 0.0)
## Vozes diferentes entram uma depois da outra.
const VOICE_GAP: float = 0.35
const HERO_PLACE := Vector3(4.6, 0.0, -1.0)
const ENEMY_PLACES: Array[Array] = [
	[Vector3(-4.2, 0, -1.0)],
	[Vector3(-1.6, 0, -0.7), Vector3(-6.8, 0, -2.2)],
	[Vector3(-0.8, 0, -2.4), Vector3(-4.2, 0, -0.7), Vector3(-7.8, 0, -2.4)],
]
const DEFEND_EFFECT: EffectData = preload("res://data/effects/defender.tres")
const DEATH_EFFECT: EffectData = preload("res://data/effects/queda.tres")
const SKIP_EFFECT: EffectData = preload("res://data/effects/sem_vez.tres")
const BREAK_EFFECT: EffectData = preload("res://data/effects/concentracao_quebrada.tres")
const BOSS_MUSIC: AudioStream = preload("res://assets/musica/chefe.ogg")
## A música some rápido para a vitória e a derrota aparecerem.
const MUSIC_FADE: float = 0.4
const HIT_SOUND: AudioStream = preload("res://assets/sons/batalha/golpe.tres")
const BIG_HIT_SOUND: AudioStream = preload("res://assets/sons/batalha/golpe_forte.tres")
const HERO_HIT_SOUND: AudioStream = preload("res://assets/sons/batalha/golpe_no_heroi.tres")
const HEAL_SOUND: AudioStream = preload("res://assets/sons/batalha/cura.wav")
const BOOST_SOUND: AudioStream = preload("res://assets/sons/batalha/reforco.wav")
const AILMENT_SOUND: AudioStream = preload("res://assets/sons/batalha/estado.wav")
const COIN_SOUND: AudioStream = preload("res://assets/sons/batalha/moeda.wav")
const ON_TIME_SOUND: AudioStream = preload("res://assets/sons/batalha/no_ponto.wav")
const SHELL_SOUND: AudioStream = preload("res://assets/sons/batalha/casco.wav")
const THREAT_SOUND: AudioStream = preload("res://assets/sons/batalha/ameaca.wav")
const DIVE_SOUND: AudioStream = preload("res://assets/sons/batalha/mergulho.wav")
const FLEE_SOUND: AudioStream = preload("res://assets/sons/batalha/fuga.wav")
const VICTORY_SOUND: AudioStream = preload("res://assets/sons/batalha/vitoria.wav")
const LEVEL_SOUND: AudioStream = preload("res://assets/sons/batalha/nivel.wav")
const DEFEAT_SOUND: AudioStream = preload("res://assets/sons/batalha/derrota_batalha.wav")
const RALLY_STATUS: StringName = &"reforcado"
const SUBMERGED_STATUS: StringName = &"mergulhado"
const COVERED_STATUS: StringName = &"protegido"
const LOCKED_STATUS: StringName = &"trancado"
## Mais claro que a barra de magia, para ler sobre o cenário.
const DRAINED_COLOR := Color(0.62, 0.88, 1.0)
const STATUS_PATH: String = "res://data/status/%s.tres"
const EXECUTED_TEXT: String = "Cumpra-se!"
const ON_TIME_TEXT: String = "No Ponto!"
const CHALLENGE_TEXT: String = "Mais um nome riscado."
const DODGED_TEXT: String = "Não achou!"
const COMBO_SHOUTS: Dictionary[CardHand.Combo, String] = {
	CardHand.Combo.NONE: "!",
	CardHand.Combo.ALL_SAME: ": trinca, em dobro!",
	CardHand.Combo.ALL_DIFFERENT: ": três cores, acerta todos!",
}
const DAMAGE := Color("fff3a6")
const HURT := Color("ff8d5a")
const HEAL := Color("9be07f")
const ON_TIME := Color("ffe27a")

## Trocáveis nos testes, para acabar a luta sem mudar de cena.
## A música da luta comum neste cenário. Chefe e quem tem a própria não a usam.
@export var music: AudioStream = preload("res://assets/musica/batalha_1.ogg")

var leave: Callable = SceneRouter.return_from_battle
var leave_defeated: Callable = SceneRouter.return_after_defeat

## A bancada de habilidades não ensina nem mexe no save.
var teaches: bool = true

var battle: Battle

var _hero_data: HeroData
var _mode: ModeData
var _request: BattleRequest
var _hero_unit := BattleUnit.new()
var _floor := FloorView.new()
var _enemy_units: Array[BattleUnit] = []
var _enemy_life: Array[float] = []
var _skill: SkillData
var _item: ItemData
var _dialogue: DialogueUI = DIALOGUE_UI.instantiate()
var _chatter: BattleChatter
# Turno da última lição: é uma por turno, mesmo com ação de graça.
var _taught_turn: int = 0
# Efeito do golpe em andamento: diz o peso do próximo dano.
var _effect: EffectData
# Doses de cada tipo no herói: o desenho em volta dele é um só.
var _doses: Dictionary[StringName, int] = {}
# Em golpe que pega todos, os resultados saem quase juntos.
var _pace: float = 1.0
var _is_animating: bool = false
# O golpe que vai ser animado espera o botão, e o que o jogador fez.
var _asks_press: bool = false
var _is_on_time: bool = false
# Quanto esta luta já acelerou o relógio do jogo.
var _speed: float = 1.0

@onready var _camera: BattleCamera = $Camera3D
@onready var _stage: Node3D = $Stage
@onready var _units: Node3D = $Stage/Units
@onready var _spirits: SpiritGroup = $Stage/Spirits
@onready var _effects: EffectPlayer = $Stage/Effects
@onready var _ui: BattleUI = $BattleUI


func _ready() -> void:
	_hero_data = GameState.hero_or_default()
	_mode = GameState.mode if GameState.mode != null else DEFAULT_MODE
	if GameState.battle == null:
		GameState.battle = BattleRequest.new([DEFAULT_ENEMY], DEFAULT_ROOM, Vector3(-7, 0, 1.5))
	_request = GameState.battle
	var has_boss: bool = _request.enemies.any(func(enemy: EnemyData) -> bool: return enemy.is_boss)
	AudioBus.play_music(_song(has_boss))
	var rng := RandomNumberGenerator.new()
	rng.randomize()
	var progress: HeroProgress = GameState.progress if _request.run == null else _request.run.progress
	battle = Battle.new(
		progress.stats, progress.items, _request.enemies, _mode, CONFIG, rng, _request.is_retry
	)
	# A nova tentativa do modo História e as fichas trocadas já começam com a vida cheia.
	if _request.run != null or not _request.is_retry and not _request.is_challenge:
		battle.hero.enter_with(progress.life, progress.magic)
	battle.purse = progress.coins
	_stage.add_child(_floor)
	_place_units()
	add_child(_dialogue)
	_chatter = BattleChatter.new(_hero_data.battle_lines, CHATTER, has_boss, GameState.last_battle_moment, rng)
	_ui.setup(_hero_data, battle, _camera, CONFIG)
	_ui.status.show_branch(GameState.progress.tree.leading_branch())
	_ui.menu.action_chosen.connect(_on_action_chosen)
	_ui.say("")
	if has_boss:
		var boss: int = _request.enemies.find_custom(func(enemy: EnemyData) -> bool: return enemy.is_boss)
		_camera.stand_before(_enemy_units[boss].position)
	Settings.changed.connect(_refresh_speed)
	Settings.changed.connect(_refresh_press)
	_refresh_press()
	await get_tree().process_frame
	_animate(true)
	_greet()
	await _camera.open()
	_speak(BattleLines.Moment.START)
	_run(battle.start())


# A primeira música própria do grupo, ou a de sempre.
func _song(has_boss: bool) -> AudioStream:
	for enemy: EnemyData in _request.enemies:
		if enemy.song() != null:
			return enemy.song()
	return BOSS_MUSIC if has_boss else music


# Cada voz uma vez: três lobos não uivam por cima um do outro.
func _greet() -> void:
	var voices: Array[VoiceData] = []
	for enemy: BattleEnemy in battle.enemies:
		if enemy.data.voice != null and enemy.data.voice not in voices:
			voices.append(enemy.data.voice)
	for i: int in voices.size():
		var tween: Tween = create_tween()
		tween.tween_interval(i * VOICE_GAP)
		tween.tween_callback(AudioBus.play.bind(voices[i].entrance))


func _process(_delta: float) -> void:
	for i: int in _enemy_units.size():
		var unit: BattleUnit = _enemy_units[i]
		_ui.place_plate(
			i, unit.position + Vector3.UP * unit.height,
			_is_giant(unit.bulk, _enemy_units.size()), unit.position + Vector3.RIGHT * unit.reach
		)


# Qualquer que seja a saída, a música e a pressa da luta não vão para o mapa.
func _exit_tree() -> void:
	_animate(false)
	AudioBus.stop_music(MUSIC_FADE)


func _place_units() -> void:
	_units.add_child(_hero_unit)
	_hero_unit.position = HERO_PLACE
	_spirits.position = HERO_PLACE
	_hero_unit.setup(_hero_data.battle_sheet_for(GameState.progress.forge.path), false)
	for i: int in _request.enemies.size():
		var unit := BattleUnit.new()
		_units.add_child(unit)
		unit.position = ENEMY_PLACES[_request.enemies.size() - 1][i]
		unit.setup(_request.enemies[i].battle_sheet, true)
		_enemy_units.append(unit)
		_enemy_life.append(battle.enemies[i].max_life)


func _on_action_chosen(action: BattleAction) -> void:
	_skill = action.skill
	_item = action.item
	var flees: bool = action.kind == BattleAction.Kind.FLEE
	var spent: int = 0 if _skill != null and battle.hero.is_free(_skill) else 1
	_ui.status.set_actions(0 if flees else battle.actions_left - spent)
	_run(battle.act(action))


func _run(events: Array[BattleEvent]) -> void:
	_animate(true)
	await _play_all(events)
	# A batalha para em cada golpe, até saber do botão.
	while battle.is_waiting:
		await _play_all(battle.resume(_is_on_time))
	_animate(false)
	if battle.outcome != Battle.Outcome.ONGOING:
		_request.report = BattleReport.of(battle)
		if _request.run != null:
			_request.run.record(battle)
			# Já gravado: fechar o jogo na tela de vitória não perde a fila inteira.
			if _request.run.is_finished():
				GameState.finish_queue(_request.run.turns)
	match battle.outcome:
		Battle.Outcome.ONGOING:
			_ui.say("")
			_ui.status.set_actions(battle.actions_left)
			if _chatter.is_low(battle.hero.life, battle.hero.max_life):
				_speak(BattleLines.Moment.LOW_LIFE)
			await _teach()
			_ui.menu.open()
		Battle.Outcome.VICTORY:
			_hero_unit.celebrate()
			await _pause(_speak(BattleLines.Moment.VICTORY))
			await _show_victory()
			leave.call(battle.outcome)
		Battle.Outcome.FLED:
			GameState.progress.keep_from(battle)
			AudioBus.stop_music(MUSIC_FADE)
			AudioBus.play(FLEE_SOUND)
			_ui.say("Você fugiu!")
			await _pause(0.7)
			leave.call(battle.outcome)
		Battle.Outcome.DEFEAT:
			await _show_defeat()


func _play_all(events: Array[BattleEvent]) -> void:
	_is_on_time = false
	for i: int in events.size():
		_asks_press = battle.is_waiting and i == events.size() - 1
		await _play(events[i])
	_asks_press = false


# O efeito de um golpe, com o anel por cima quando a batalha espera o botão.
func _play_blow(source: BattleUnit, targets: Array[BattleUnit]) -> void:
	if not _asks_press or targets.is_empty():
		await _effects.play(_effect, source, targets)
		return
	var delay: float = _ui.open_ring(_effect.hit_time, _speed, targets[0])
	if delay > 0.0:
		await _pause(delay)
	await _effects.play(_effect, source, targets)
	_is_on_time = await _ui.close_ring()
	if _is_on_time:
		AudioBus.play(ON_TIME_SOUND)
		var index: int = _enemy_units.find(targets[0])
		_ui.pop_number(_head(index) + Vector3.DOWN * 0.7, ON_TIME_TEXT, ON_TIME)


func _refresh_press() -> void:
	battle.waits_for_press = Settings.data.has_timed_press


# Só os golpes correm: menu, conversa e fim de luta ficam no tempo normal.
func _animate(is_animating: bool) -> void:
	_is_animating = is_animating
	_refresh_speed()


func _refresh_speed() -> void:
	var speed: float = FAST_SPEED if _is_animating and Settings.data.has_fast_battles else 1.0
	if speed == _speed:
		return
	Engine.time_scale *= speed / _speed
	_speed = speed
	_ui.set_pace(speed)


# Devolve quanto tempo a frase fica na tela. Zero: ele não disse nada.
func _speak(moment: BattleLines.Moment) -> float:
	var text: String = _chatter.line_for(moment)
	GameState.last_battle_moment = _chatter.last_moment
	return _ui.speak(text, _head(BattleEvent.HERO) + BALLOON_LIFT) if text != "" else 0.0


# Uma vez na campanha. Já fica salvo, porque perder a luta volta ao último save.
func _talk_once(id: StringName, dialogue: DialogueData) -> void:
	var mark := StringName(TALKED % id)
	if dialogue == null or GameState.progress.is_cleared(mark):
		return
	GameState.progress.clear(mark)
	GameState.save()
	_ui.say("")
	_animate(false)
	await _dialogue.play(dialogue)
	_animate(true)


# No começo do turno, antes do menu. Luta que acaba cedo deixa o resto para a próxima.
func _teach() -> void:
	if not teaches or battle.turn == _taught_turn or battle.actions_left < CONFIG.actions_per_turn:
		return
	var lesson: BattleLesson = LESSONS.next_for(GameState.progress, Settings.data.has_timed_press)
	if lesson == null:
		return
	_taught_turn = battle.turn
	GameState.progress.clear(lesson.id)
	GameState.save()
	await _dialogue.play(lesson.dialogue)


func _show_victory() -> void:
	var text: String = "Venceu em %d turnos.\n" % battle.turn
	if _request.is_challenge:
		AudioBus.stop_music(MUSIC_FADE)
		AudioBus.play(VICTORY_SOUND, 0.0, false)
		await _ui.show_ending("VITÓRIA!", text + CHALLENGE_TEXT)
		return
	var progress: HeroProgress = GameState.progress
	var reward: BattleReward = progress.win(battle)
	if reward.experience > 0:
		text += "+%d de experiência\n" % reward.experience
	AudioBus.stop_music(MUSIC_FADE)
	AudioBus.play(VICTORY_SOUND, 0.0, false)
	await _ui.show_ending("VITÓRIA!", text + "+%d moedas" % reward.coins + _dropped_text())
	if reward.new_level > 0:
		AudioBus.play(LEVEL_SOUND, 0.0, false)
		var stats: HeroBattleData = progress.stats
		await _ui.show_ending("Nível %d!" % reward.new_level, "Vida %d   Magia %d\nAtaque %d   Defesa %d\nVida e magia recuperadas.%s" % [
			roundi(stats.life), stats.magic, roundi(stats.attack), roundi(stats.defense),
			"\nHá um nó para acender na fogueira." if progress.tree.can_light_any() else ""
		])


func _dropped_text() -> String:
	var text: String = ""
	for material: MaterialData in GameState.CONFIG.forge.dropped_by(_request.encounter_id):
		text += "\n+1 %s" % material.display_name
	return text


func _show_defeat() -> void:
	AudioBus.stop_music(MUSIC_FADE)
	AudioBus.play(DEFEAT_SOUND, 0.0, false)
	if not _request.is_challenge:
		GameState.progress.lose(battle)
	await _ui.show_ending("DEUS", SCOLDS.lines.pick_random())
	if _mode.retry_life_bonus > 0.0 and not _request.is_retry and _request.run == null:
		_request.is_retry = true
		var bonus: int = roundi(_mode.retry_life_bonus * 100.0)
		await _ui.show_ending("DEUS", "Vai de novo, com %d%% a mais de vida. Não espalha." % bonus)
		SceneRouter.go_to_battle(_request)
	elif _request.is_challenge:
		leave.call(battle.outcome)
	else:
		leave_defeated.call()


func _play_consumed(target: int) -> void:
	if _skill.consumed_effect != null:
		_effect = _skill.consumed_effect
		await _effects.play(_effect, _hero_unit, [_enemy_units[target]])


func _play(event: BattleEvent) -> void:
	match event.type:
		BattleEvent.Type.TURN_STARTED:
			_ui.status.set_actions(CONFIG.actions_per_turn)
		BattleEvent.Type.TURN_LOST:
			_ui.status.set_actions(0)
			AudioBus.play(AILMENT_SOUND)
			if event.key == &"":
				_ui.say("%s perdeu a cabeça e o turno!" % _hero_data.display_name)
			else:
				_ui.say("%s: %s não consegue agir!" % [_status(event.key).display_name, _hero_data.display_name])
			await _pause(0.9)
		BattleEvent.Type.INTENT:
			_ui.plate(event.source).show_intent(
				battle.enemies[event.source].move_by_id(event.key),
				battle.extra_hits(battle.enemies[event.source]), battle.enemies[event.source].concentration > 0.0
			)
		BattleEvent.Type.ACTION:
			await _play_action(event)
		BattleEvent.Type.SUMMON_ATTACK:
			var summon: SummonData = _spirits.summon_at(int(event.amount))
			_ui.say("%s ataca!" % summon.display_name)
			_effect = summon.effect
			_pace = 1.0
			_spirits.dive(int(event.amount), _enemy_units[event.target].point(0.5))
			await _effects.play(_effect, _hero_unit, [_enemy_units[event.target]])
		BattleEvent.Type.SUMMON_HEAL:
			var healer: SummonData = _spirits.summon_at(int(event.amount))
			_ui.say("%s cura %s." % [healer.display_name, _hero_data.display_name])
			_effect = healer.effect
			await _effects.play(_effect, _hero_unit, [])
		BattleEvent.Type.DAMAGE:
			await _play_damage(event)
		BattleEvent.Type.EXECUTED:
			_ui.pop_number(_head(event.target) + Vector3.UP * 0.5, EXECUTED_TEXT, HURT)
		BattleEvent.Type.HEAL:
			AudioBus.play(HEAL_SOUND)
			_ui.status.change_life(event.amount)
			_ui.pop_number(_head(BattleEvent.HERO), "+%d" % roundi(event.amount), HEAL)
			await _pause(0.35)
		BattleEvent.Type.MAGIC_CHANGED:
			_ui.status.set_magic(event.amount)
		BattleEvent.Type.GAUGE_CHANGED:
			_ui.status.set_gauge(event.amount)
			_spirits.set_power(event.amount / battle.hero.data.gauge.maximum)
		BattleEvent.Type.LIFE_CHARGED:
			var gauge: GaugeData = _hero_data.battle.gauge
			_ui.say(gauge.charge_message)
			_effect = gauge.charge_effect
			_pace = 1.0
			await _effects.play(_effect, _hero_unit, [_hero_unit])
			await _play_damage(event)
		BattleEvent.Type.CHARGE_HURT:
			_ui.say("%s também apanha da cobrança!" % battle.enemies[event.target].data.display_name)
			_effect = battle.hero.data.gauge.charge_effect
			_pace = 1.0
			await _effects.play(_effect, _hero_unit, [_enemy_units[event.target]])
			await _play_damage(event)
		BattleEvent.Type.SECOND_WIND:
			AudioBus.play(BOOST_SOUND)
			_ui.say("%s se recusa a cair!" % _hero_data.display_name)
			await _pause(0.6)
		BattleEvent.Type.AIM_CHANGED:
			_ui.status.set_aim(int(event.amount) as BattleHero.Aim)
		BattleEvent.Type.RICOCHET:
			_effect = _hero_data.battle.aim.ricochet_effect
			await _play_blow(_hero_unit, [_enemy_units[event.target]])
		BattleEvent.Type.STATUS_ADDED:
			var status: StatusData = _status(event.key)
			AudioBus.play(AILMENT_SOUND)
			_enemy_units[event.target].add_status(status)
			_ui.pop_number(_head(event.target) + Vector3.DOWN * 0.7, status.display_name, status.color)
			await _pause(0.3 * _pace)
		BattleEvent.Type.STATUS_REMOVED:
			_enemy_units[event.target].remove_status(_status(event.key))
			await _play_consumed(event.target)
		BattleEvent.Type.STATUS_SPARED:
			await _play_consumed(event.target)
			_ui.say("%s continua no alvo!" % _status(event.key).display_name)
		BattleEvent.Type.CURSE_ENDED:
			_enemy_units[event.target].remove_status(_status(event.key))
		BattleEvent.Type.RECOVERY_DENIED:
			var denial: StatusData = _status(event.key)
			_ui.say("%s não pode se recuperar!" % battle.enemies[event.target].data.display_name)
			_effect = denial.hurt_effect
			await _effects.play(_effect, _hero_unit, [_enemy_units[event.target]])
			await _pause(0.4)
		BattleEvent.Type.BARRIER_ADDED:
			AudioBus.play(BOOST_SOUND)
			_hero_unit.add_status(_status(event.key))
			await _pause(0.3)
		BattleEvent.Type.BOOST_ADDED:
			AudioBus.play(BOOST_SOUND)
			_hero_unit.add_status(_status(event.key))
			_ui.pop_number(_head(BattleEvent.HERO), _status(event.key).display_name, _status(event.key).color)
			await _pause(0.3)
		BattleEvent.Type.BOOST_ENDED:
			_hero_unit.remove_status(_status(event.key))
		BattleEvent.Type.BARRIER_ENDED:
			_hero_unit.remove_status(_status(event.key))
		BattleEvent.Type.CURSE_HURT:
			_effect = _status(event.key).hurt_effect
			_pace = AREA_PACE
			await _effects.play(_effect, _hero_unit, [_enemy_units[event.target]])
			await _play_damage(event)
		BattleEvent.Type.INK_CHANGED:
			_ui.status.set_ink(event.target, int(event.amount))
		BattleEvent.Type.DRINK_ADDED:
			AudioBus.play(BOOST_SOUND)
			_change_doses(event.key, 1, event.amount > 0.0)
			var drink: StatusData = _status(event.key)
			_ui.pop_number(_head(BattleEvent.HERO), drink.display_name, drink.color)
			await _pause(0.3)
		BattleEvent.Type.DRINK_ENDED:
			_change_doses(event.key, -1, event.amount > 0.0)
		BattleEvent.Type.KEPT_COOL:
			_ui.say("%s mantém a cabeça fria: perde só uma ação." % _hero_data.display_name)
			await _pause(0.6)
		BattleEvent.Type.OVERDOSE:
			var lab: LabData = _hero_data.battle.lab
			_ui.say(lab.overdose_message)
			_effect = lab.overdose_effect
			await _effects.play(_effect, _hero_unit, [_hero_unit])
			_hero_unit.hurt()
			await _pause(0.6)
		BattleEvent.Type.HAND_CHANGED:
			_ui.status.show_hand(battle.hero.hand)
		BattleEvent.Type.CARD_PLAYED:
			await _play_card(event)
		BattleEvent.Type.PUNISHED:
			var curse: StatusData = _status(event.key)
			_ui.say(curse.punish_message)
			_effect = curse.punish_effect
			_pace = 1.0
			await _effects.play(_effect, _hero_unit, [_enemy_units[event.target]])
			await _play_damage(event)
		BattleEvent.Type.MARKS_CHANGED:
			_ui.plate(event.target).set_marks(battle.hero.data.marks, int(event.amount))
		BattleEvent.Type.MARKS_HURT:
			_effect = _hero_data.battle.marks.effect
			_pace = AREA_PACE
			await _effects.play(_effect, _hero_unit, [_enemy_units[event.target]])
			await _play_damage(event)
		BattleEvent.Type.SHELL_BROKEN:
			await _play_shell(event.target, true)
		BattleEvent.Type.SHELL_RESTORED:
			await _play_shell(event.target, false)
		BattleEvent.Type.INTENT_BLOCKED:
			AudioBus.play(AILMENT_SOUND)
			_ui.plate(event.target).block_intent()
			_enemy_units[event.target].hurt()
			await _pause(0.6)
		BattleEvent.Type.CONCENTRATION_CHANGED:
			_ui.plate(event.target).set_concentration(event.amount)
		BattleEvent.Type.SPELL_BROKEN:
			_ui.plate(event.target).block_intent()
			_ui.say("%s perdeu a concentração!" % battle.enemies[event.target].data.display_name)
			_ui.pop_number(_head(event.target) + Vector3.UP * 0.6, "Interrompeu!", EnemyPlate.SPELL)
			_speak(BattleLines.Moment.SPELL_BROKEN)
			await _effects.play(BREAK_EFFECT, _hero_unit, [_enemy_units[event.target]])
			await _pause(0.4)
		BattleEvent.Type.ENEMY_HEALED:
			AudioBus.play(HEAL_SOUND)
			_enemy_life[event.target] += event.amount
			_ui.plate(event.target).set_life(_enemy_life[event.target] / battle.enemies[event.target].max_life)
			_ui.pop_number(_head(event.target), "+%d" % maxi(1, roundi(event.amount)), HEAL)
			await _pause(0.35)
		BattleEvent.Type.RALLIED:
			AudioBus.play(BOOST_SOUND)
			_enemy_units[event.target].add_status(_status(RALLY_STATUS))
			_ui.pop_number(_head(event.target) + Vector3.DOWN * 0.7, _status(RALLY_STATUS).display_name, _status(RALLY_STATUS).color)
			await _pause(0.3)
		BattleEvent.Type.RALLY_ENDED:
			_enemy_units[event.target].remove_status(_status(RALLY_STATUS))
		BattleEvent.Type.AILMENT_ADDED:
			AudioBus.play(AILMENT_SOUND)
			_hero_unit.add_status(_status(event.key))
			_ui.pop_number(_head(BattleEvent.HERO) + Vector3.DOWN * 0.7, _status(event.key).display_name, _status(event.key).color)
			if _status(event.key).hint != "":
				_ui.say(_status(event.key).hint)
				await _pause_to_read(0.7)
			await _pause(0.4)
		BattleEvent.Type.AILMENT_HURT:
			_effect = _status(event.key).hurt_effect
			_pace = AREA_PACE
			await _effects.play(_effect, _hero_unit, [_hero_unit])
			await _play_damage(event)
		BattleEvent.Type.AILMENT_ENDED:
			_hero_unit.remove_status(_status(event.key))
		BattleEvent.Type.PHASE_STARTED:
			var voice: VoiceData = battle.enemies[event.source].data.voice
			# A primeira etapa é anunciada na chegada, quando a voz de entrada já toca.
			if voice == null or int(event.amount) > 0:
				AudioBus.play(voice.rage if voice != null and voice.rage != null else THREAT_SOUND)
			var phase: EnemyPhaseData = battle.enemies[event.source].data.phases[int(event.amount)]
			if phase.music != null:
				AudioBus.change_music(phase.music)
			_ui.say(phase.announcement)
			_enemy_units[event.source].hurt()
			if phase.sheet != null:
				_enemy_units[event.source].change_sheet(phase.sheet)
			await _pause_to_read(1.0 + phase.announcement.length() * READING_PACE)
		BattleEvent.Type.TURN_SKIPPED:
			_ui.say("%s perdeu a vez!" % battle.enemies[event.source].data.display_name)
			_ui.plate(event.source).clear_intent()
			await _effects.play(SKIP_EFFECT, _hero_unit, [_enemy_units[event.source]])
		BattleEvent.Type.COVER_STARTED:
			_enemy_units[event.target].add_status(_status(COVERED_STATUS))
		BattleEvent.Type.COVER_ENDED:
			AudioBus.play(SHELL_SOUND)
			_enemy_units[event.target].remove_status(_status(COVERED_STATUS))
			_ui.pop_number(_head(event.target), "Sem proteção!", _status(COVERED_STATUS).color)
			await _pause(0.4)
		BattleEvent.Type.MAGIC_DRAINED:
			AudioBus.play(AILMENT_SOUND)
			_ui.pop_number(_head(BattleEvent.HERO) + Vector3.DOWN * 0.7, "-%d de magia" % roundi(event.amount), DRAINED_COLOR)
			await _pause(0.3)
		BattleEvent.Type.COINS_STOLEN:
			AudioBus.play(COIN_SOUND)
			_ui.pop_number(_head(BattleEvent.HERO) + Vector3.DOWN * 0.7, "-%d moedas" % roundi(event.amount), DAMAGE)
			await _pause(0.4)
		BattleEvent.Type.BLUNTED:
			AudioBus.play(AILMENT_SOUND)
			_ui.pop_number(_head(event.target), "Nem arranhou!", HURT)
			await _pause(0.5)
		BattleEvent.Type.DODGED:
			AudioBus.play(FLEE_SOUND)
			_ui.pop_number(_head(BattleEvent.HERO), DODGED_TEXT, HEAL)
			await _pause(0.4)
		BattleEvent.Type.SKILL_LOCKED:
			AudioBus.play(AILMENT_SOUND)
			_hero_unit.add_status(_status(LOCKED_STATUS))
			_ui.say("%s trancada por %d turnos!" % [_skill_name(event.key), roundi(event.amount)])
			_ui.pop_number(_head(BattleEvent.HERO) + Vector3.DOWN * 0.7, _status(LOCKED_STATUS).display_name, _status(LOCKED_STATUS).color)
			await _pause(0.9)
		BattleEvent.Type.SKILL_UNLOCKED:
			_hero_unit.remove_status(_status(LOCKED_STATUS))
		BattleEvent.Type.DEFENDED:
			_ui.say("%s se defende." % _hero_data.display_name)
			await _effects.play(DEFEND_EFFECT, _hero_unit, [])
		BattleEvent.Type.FLOOR_LIT:
			_ui.say("%s acende o óleo!" % _hero_data.display_name)
			_effect = CONFIG.ground.light_effect
			await _effects.play(_effect, _hero_unit, [_enemy_units[0]])
		BattleEvent.Type.FLOOR_CHANGED:
			_floor.show_state(int(event.amount) as FloorData.State)
			_ui.show_floor(int(event.amount) as FloorData.State, event.target)
			await _pause(0.3)
		BattleEvent.Type.BURNED:
			_ui.say("O chão está em chamas!")
			_effect = CONFIG.ground.burn_effect
			_pace = AREA_PACE
			var burned: BattleUnit = _hero_unit if event.target == BattleEvent.HERO else _enemy_units[event.target]
			await _effects.play(_effect, _hero_unit, [burned])
			await _play_damage(event)
		BattleEvent.Type.SUBMERGED:
			AudioBus.play(DIVE_SOUND)
			_ui.pop_number(_head(event.target), "Mergulhou!", _status(SUBMERGED_STATUS).color)
			await _enemy_units[event.target].sink()
			_enemy_units[event.target].add_status(_status(SUBMERGED_STATUS))
		BattleEvent.Type.SURFACED:
			AudioBus.play(DIVE_SOUND)
			_enemy_units[event.target].remove_status(_status(SUBMERGED_STATUS))
			if event.amount > 0.0:
				_ui.say("O fogo tirou %s do fundo!" % battle.enemies[event.target].data.display_name)
			await _enemy_units[event.target].rise()
		BattleEvent.Type.SUMMONED:
			_spirits.add(_skill.summon)
			await _pause(0.4)
		BattleEvent.Type.SUMMON_ENDED:
			_spirits.remove(int(event.amount))
			await _pause(0.4)
		BattleEvent.Type.TALK:
			var talker: EnemyData = battle.enemies[event.target].data
			await _talk_once(talker.id, talker.talk)
		BattleEvent.Type.REVIVED:
			_ui.say("%s acende e segura a queda!" % battle.spent_gear.display_name)
			_effect = battle.spent_gear.effect
			await _effects.play(_effect, _hero_unit, [])
		BattleEvent.Type.DEATH:
			if event.target == BattleEvent.HERO:
				await _hero_unit.fall(false)
			else:
				_ui.plate(event.target).hide()
				var fallen: VoiceData = battle.enemies[event.target].data.voice
				if fallen != null:
					AudioBus.play(fallen.defeat)
				var unit: BattleUnit = _enemy_units[event.target]
				unit.vanishing.connect(func() -> void: _effects.play(DEATH_EFFECT, _hero_unit, [unit]), CONNECT_ONE_SHOT)
				await unit.fall(true)


func _play_action(event: BattleEvent) -> void:
	_pace = AREA_PACE if event.target == BattleEvent.ALL_ENEMIES else 1.0
	if event.source != BattleEvent.HERO:
		var enemy: BattleEnemy = battle.enemies[event.source]
		var move: EnemyMoveData = enemy.move_by_id(event.key)
		if not move.taunt.is_empty():
			_ui.say(move.taunt)
			await _pause_to_read(1.0 + move.taunt.length() * READING_PACE)
			await _talk_once(move.id, move.answer)
		_ui.say("%s usa %s!" % [enemy.data.display_name, move.display_name.trim_suffix("!")])
		_ui.plate(event.source).clear_intent()
		await _pause(0.2)
		_effect = move.effect
		var returned: SkillData = battle.hero.last_skill if move.mirror_ratio > 0.0 else null
		# Sem dano para devolver, o espelho mostra o golpe dele mesmo.
		if returned != null and battle.hero.last_skill_damage > 0.0 and returned.effect != null:
			_ui.say("%s devolve %s!" % [enemy.data.display_name, returned.display_name])
			_effect = returned.effect
		await _play_blow(_enemy_units[event.source], [_hero_unit])
	elif _item != null:
		_ui.say("%s usa %s." % [_hero_data.display_name, _item.display_name])
		_effect = _item.effect
		# Sem alvo, o efeito fica só no herói.
		await _effects.play(_effect, _hero_unit, _units_hit(event.target))
	else:
		_ui.say("%s usa %s!" % [_hero_data.display_name, _spoken_name(_skill)])
		var is_crooked: bool = event.amount > 0.0
		if is_crooked:
			_ui.say("A flecha saiu torta!")
		_effect = _skill.crooked_effect if is_crooked else _skill.effect
		var units: Array[BattleUnit] = _units_hit(event.target)
		if _skill.required_status != &"":
			units = units.filter(func(unit: BattleUnit) -> bool: return unit.has_status(_skill.required_status))
		await _play_blow(_hero_unit, units)


func _play_card(event: BattleEvent) -> void:
	var cards: Array[CardData] = _hero_data.battle.deck.cards
	var card: CardData = cards[cards.find_custom(func(other: CardData) -> bool: return other.id == event.key)]
	var combo: CardHand.Combo = int(event.amount) as CardHand.Combo
	_pace = AREA_PACE if event.target == BattleEvent.ALL_ENEMIES else 1.0
	_ui.say("Carta %s%s" % [card.display_name.to_lower(), COMBO_SHOUTS[combo]])
	_effect = battle.hero.data.card_skill(card).effect
	await _play_blow(_hero_unit, _units_hit(event.target))


func _change_doses(status: StringName, difference: int, weighs: bool) -> void:
	var before: int = _doses.get(status, 0)
	_doses[status] = before + difference
	if weighs:
		_ui.status.change_doses(difference)
	if before == 0:
		_hero_unit.add_status(_status(status))
	elif _doses[status] == 0:
		_hero_unit.remove_status(_status(status))


func _play_shell(target: int, is_broken: bool) -> void:
	var enemy: EnemyData = battle.enemies[target].data
	AudioBus.play(SHELL_SOUND if is_broken else BOOST_SOUND)
	_enemy_units[target].change_sheet(enemy.broken_sheet if is_broken else enemy.battle_sheet)
	var label: String = enemy.broken_label if is_broken else enemy.restored_label
	_ui.pop_number(_head(target) + Vector3.UP * 0.6, label, DAMAGE if is_broken else HEAL)
	await _pause(0.5)


func _play_damage(event: BattleEvent) -> void:
	var amount: int = maxi(1, roundi(event.amount))
	if _effect.is_big:
		AudioBus.play(BIG_HIT_SOUND)
	if event.target == BattleEvent.HERO:
		AudioBus.play(HERO_HIT_SOUND)
		_ui.status.change_life(-event.amount)
		_ui.pop_number(_head(BattleEvent.HERO), str(amount), HURT, _effect.is_big)
		_hero_unit.hurt(_effect.is_big)
	else:
		if not _effect.is_big:
			AudioBus.play(HIT_SOUND)
		var left: float = maxf(0.0, _enemy_life[event.target] - event.amount)
		_enemy_life[event.target] = left
		_ui.plate(event.target).set_life(left / battle.enemies[event.target].max_life)
		_ui.pop_number(_head(event.target), str(amount), DAMAGE, _effect.is_big)
		_enemy_units[event.target].hurt(_effect.is_big)
	if _effect.is_big:
		_camera.kick()
	await _freeze(_effect.hit_stop)
	await _pause((0.6 if _effect.is_big else 0.42) * _pace)


static func _is_giant(bulk: float, enemies: int) -> bool:
	return enemies == 1 and bulk >= GIANT_BULK


func _head(index: int) -> Vector3:
	var unit: BattleUnit = _hero_unit if index == BattleEvent.HERO else _enemy_units[index]
	return unit.position + Vector3.UP * (unit.height * 0.75)


func _units_hit(target: int) -> Array[BattleUnit]:
	var units: Array[BattleUnit] = []
	if target == BattleEvent.ALL_ENEMIES:
		for i: int in _enemy_units.size():
			if _enemy_life[i] > 0.0:
				units.append(_enemy_units[i])
	elif target != BattleEvent.HERO:
		units.append(_enemy_units[target])
	return units


func _status(id: StringName) -> StatusData:
	return load(STATUS_PATH % id)


# Personagens e efeitos param por um instante; a câmera continua tremendo.
func _freeze(seconds: float) -> void:
	if seconds <= 0.0:
		return
	_stage.process_mode = Node.PROCESS_MODE_DISABLED
	await _pause(seconds)
	_stage.process_mode = Node.PROCESS_MODE_INHERIT


func _pause(seconds: float) -> void:
	await get_tree().create_timer(seconds, false).timeout


# O mesmo tempo de leitura, com a luta acelerada ou não.
func _pause_to_read(seconds: float) -> void:
	await _pause(seconds * _speed)


func _skill_name(id: StringName) -> String:
	for skill: SkillData in battle.hero.data.skills:
		if skill.id == id:
			return skill.display_name
	return ""


## Beber e arremessar são jeitos de usar uma fórmula: o aviso diz o nome dela.
func _spoken_name(skill: SkillData) -> String:
	for known: SkillData in battle.hero.data.skills:
		if skill in known.variants:
			return known.display_name
	return skill.display_name
