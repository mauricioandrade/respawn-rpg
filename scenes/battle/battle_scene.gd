class_name BattleScene
extends Node3D
## Monta a luta pedida em GameState.battle, passa as escolhas para as regras de core/
## e anima, em ordem, os eventos que elas devolvem.

const DEFAULT_HERO: HeroData = preload("res://data/heroes/binga.tres")
const DEFAULT_MODE: ModeData = preload("res://data/modes/aventura.tres")
const DEFAULT_ENEMY: EnemyData = preload("res://data/enemies/gosma_de_musgo.tres")
const DEFAULT_ROOM: String = "res://scenes/world/room_1a.tscn"
const CONFIG: CombatConfig = preload("res://data/combat_config.tres")
const POTION: ItemData = preload("res://data/items/pocao.tres")
const SCOLDS: ScoldData = preload("res://data/god/broncas.tres")
## Até existir o acampamento, toda luta começa com a vida cheia e esta quantidade de poções.
const POTIONS: int = 3

const HERO_PLACE := Vector3(4.6, 0.0, -1.0)
const ENEMY_PLACES: Array[Array] = [
	[Vector3(-4.2, 0, -1.0)],
	[Vector3(-2.6, 0, -0.7), Vector3(-6.6, 0, -2.2)],
	[Vector3(-1.8, 0, -2.4), Vector3(-4.6, 0, -0.7), Vector3(-7.6, 0, -2.4)],
]
const SOAKED: StringName = &"encharcado"
const DAMAGE := Color("fff3a6")
const HURT := Color("ff8d5a")
const HEAL := Color("9be07f")

## Trocáveis nos testes, para acabar a luta sem mudar de cena.
var leave: Callable = SceneRouter.return_from_battle
var leave_defeated: Callable = SceneRouter.return_to_last_save

var battle: Battle

var _hero_data: HeroData
var _mode: ModeData
var _request: BattleRequest
var _hero_unit := BattleUnit.new()
var _enemy_units: Array[BattleUnit] = []
var _enemy_life: Array[float] = []
var _ghosts: Array[Sprite3D] = []
var _skill: SkillData
var _time: float = 0.0

@onready var _camera: Camera3D = $Camera3D
@onready var _units: Node3D = $Units
@onready var _flash: OmniLight3D = $Flash
@onready var _ui: BattleUI = $BattleUI


func _ready() -> void:
	_hero_data = GameState.hero if GameState.hero != null else DEFAULT_HERO
	_mode = GameState.mode if GameState.mode != null else DEFAULT_MODE
	if GameState.battle == null:
		GameState.battle = BattleRequest.new([DEFAULT_ENEMY], DEFAULT_ROOM, Vector3(-7, 0, 1.5))
	_request = GameState.battle
	var rng := RandomNumberGenerator.new()
	rng.randomize()
	battle = Battle.new(
		_hero_data.battle, {POTION: POTIONS}, _request.enemies, _mode, CONFIG, rng, _request.is_retry
	)
	_place_units()
	_ui.setup(_hero_data, battle, _camera)
	_ui.menu.action_chosen.connect(_on_action_chosen)
	_ui.say("")
	await get_tree().process_frame
	_run(battle.start())


func _process(delta: float) -> void:
	_time += delta
	for i: int in _enemy_units.size():
		_ui.place_plate(i, _enemy_units[i].position + Vector3.UP * _enemy_units[i].height)
	for i: int in _ghosts.size():
		_ghosts[i].position.y = 2.6 + 0.2 * sin(_time * 3.0 + i * 2.0)


func _place_units() -> void:
	_units.add_child(_hero_unit)
	_hero_unit.position = HERO_PLACE
	_hero_unit.setup(_hero_data.battle_sheet, false)
	for i: int in _request.enemies.size():
		var unit := BattleUnit.new()
		_units.add_child(unit)
		unit.position = ENEMY_PLACES[_request.enemies.size() - 1][i]
		unit.setup(_request.enemies[i].battle_sheet, true)
		_enemy_units.append(unit)
		_enemy_life.append(battle.enemies[i].max_life)


func _on_action_chosen(action: BattleAction) -> void:
	_skill = action.skill
	var flees: bool = action.kind == BattleAction.Kind.FLEE
	_ui.status.set_actions(0 if flees else battle.actions_left - 1)
	_run(battle.act(action))


func _run(events: Array[BattleEvent]) -> void:
	for event: BattleEvent in events:
		await _play(event)
	match battle.outcome:
		Battle.Outcome.ONGOING:
			_ui.say("")
			_ui.status.set_actions(battle.actions_left)
			_ui.menu.open()
		Battle.Outcome.VICTORY:
			await _ui.show_ending("VITÓRIA!", "Venceu em %d turnos." % battle.turn)
			leave.call(battle.outcome)
		Battle.Outcome.FLED:
			_ui.say("Você fugiu!")
			await _pause(0.7)
			leave.call(battle.outcome)
		Battle.Outcome.DEFEAT:
			await _show_defeat()


func _show_defeat() -> void:
	await _ui.show_ending("DEUS", SCOLDS.lines.pick_random())
	if _mode.retry_life_bonus > 0.0 and not _request.is_retry:
		_request.is_retry = true
		var bonus: int = roundi(_mode.retry_life_bonus * 100.0)
		await _ui.show_ending("DEUS", "Vai de novo, com %d%% a mais de vida. Não espalha." % bonus)
		SceneRouter.go_to_battle(_request)
	else:
		leave_defeated.call()


func _play(event: BattleEvent) -> void:
	match event.type:
		BattleEvent.Type.TURN_STARTED:
			_ui.status.set_actions(CONFIG.actions_per_turn)
		BattleEvent.Type.TURN_LOST:
			_ui.status.set_actions(0)
			_ui.say("%s perdeu a cabeça e o turno!" % _hero_data.display_name)
			await _pause(0.9)
		BattleEvent.Type.INTENT:
			_ui.plate(event.source).show_intent(battle.enemies[event.source].move_by_id(event.key))
		BattleEvent.Type.ACTION:
			await _play_action(event)
		BattleEvent.Type.SUMMON_ATTACK:
			await _play_ghost_attack(int(event.amount), event.target)
		BattleEvent.Type.DAMAGE:
			await _play_damage(event)
		BattleEvent.Type.HEAL:
			_ui.status.change_life(event.amount)
			_ui.pop_number(_head(BattleEvent.HERO), "+%d" % roundi(event.amount), HEAL)
			await _hero_unit.glow(HEAL)
		BattleEvent.Type.MAGIC_CHANGED:
			_ui.status.set_magic(event.amount)
		BattleEvent.Type.GAUGE_CHANGED:
			_ui.status.set_gauge(event.amount)
		BattleEvent.Type.STATUS_ADDED:
			_enemy_units[event.target].set_soaked(event.key == SOAKED)
			_ui.pop_number(_head(event.target), String(event.key).capitalize(), Color("72b7ff"))
			await _pause(0.3)
		BattleEvent.Type.STATUS_REMOVED:
			_enemy_units[event.target].set_soaked(false)
		BattleEvent.Type.DEFENDED:
			_ui.say("%s se defende." % _hero_data.display_name)
			await _hero_unit.glow(Color("b9e0ff"))
		BattleEvent.Type.SUMMONED, BattleEvent.Type.SUMMON_ENDED:
			_show_ghosts(int(event.amount))
			await _pause(0.25)
		BattleEvent.Type.DEATH:
			if event.target == BattleEvent.HERO:
				await _hero_unit.fall(false)
			else:
				_ui.plate(event.target).hide()
				await _enemy_units[event.target].fall(true)


func _play_action(event: BattleEvent) -> void:
	if event.source != BattleEvent.HERO:
		var enemy: BattleEnemy = battle.enemies[event.source]
		_ui.say("%s usa %s!" % [enemy.data.display_name, enemy.move_by_id(event.key).display_name])
		_ui.plate(event.source).clear_intent()
		await _pause(0.25)
		await _enemy_units[event.source].strike()
	elif event.key == POTION.id:
		_ui.say("%s usa %s." % [_hero_data.display_name, POTION.display_name])
	else:
		_ui.say("%s usa %s!" % [_hero_data.display_name, _skill.display_name])
		if _skill.needs_target():
			await _hero_unit.strike()
			_burst(event.target, _skill.effect_color)
		else:
			await _hero_unit.glow(_skill.effect_color)


func _play_damage(event: BattleEvent) -> void:
	var amount: int = maxi(1, roundi(event.amount))
	if event.target == BattleEvent.HERO:
		_ui.status.change_life(-event.amount)
		_ui.pop_number(_head(BattleEvent.HERO), str(amount), HURT)
		await _hero_unit.hurt()
	else:
		var left: float = maxf(0.0, _enemy_life[event.target] - event.amount)
		_enemy_life[event.target] = left
		_ui.plate(event.target).set_life(left / battle.enemies[event.target].max_life)
		_ui.pop_number(_head(event.target), str(amount), DAMAGE)
		await _enemy_units[event.target].hurt()
	await _pause(0.15)


func _head(index: int) -> Vector3:
	var unit: BattleUnit = _hero_unit if index == BattleEvent.HERO else _enemy_units[index]
	return unit.position + Vector3.UP * (unit.height * 0.75)


# Clarão e faíscas da cor da habilidade.
func _burst(target: int, color: Color) -> void:
	var place: Vector3 = _enemy_units[target].position + Vector3.UP * _enemy_units[target].height * 0.5
	_flash.position = place + Vector3(0.5, 0.0, 1.5)
	_flash.light_color = color
	_flash.light_energy = 6.0
	create_tween().tween_property(_flash, "light_energy", 0.0, 0.4)
	var sparks := CPUParticles3D.new()
	var cube := BoxMesh.new()
	cube.size = Vector3.ONE * 0.12
	var material := StandardMaterial3D.new()
	material.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	material.albedo_color = color
	cube.material = material
	sparks.mesh = cube
	sparks.one_shot = true
	sparks.explosiveness = 1.0
	sparks.amount = 18
	sparks.lifetime = 0.5
	sparks.direction = Vector3(-0.4, 1.0, 0.3)
	sparks.spread = 70.0
	sparks.initial_velocity_min = 2.5
	sparks.initial_velocity_max = 5.5
	sparks.position = place + Vector3(0.0, 0.0, 0.4)
	add_child(sparks)
	sparks.emitting = true
	sparks.finished.connect(sparks.queue_free)


func _show_ghosts(amount: int) -> void:
	while _ghosts.size() > amount:
		(_ghosts.pop_front() as Sprite3D).queue_free()
	while _ghosts.size() < amount:
		var ghost := Sprite3D.new()
		ghost.texture = battle.hero.summon.sprite
		ghost.pixel_size = BattleUnit.PIXEL_SIZE * 1.4
		ghost.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
		ghost.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
		_units.add_child(ghost)
		_ghosts.append(ghost)
	for i: int in _ghosts.size():
		_ghosts[i].position = _ghost_place(i)


func _ghost_place(index: int) -> Vector3:
	return HERO_PLACE + Vector3(-1.9 - 0.3 * index, 2.6, 0.7 - 1.6 * index)


func _play_ghost_attack(index: int, target: int) -> void:
	_ui.say("O espírito ataca!")
	var ghost: Sprite3D = _ghosts[index]
	var place: Vector3 = _enemy_units[target].position
	var tween: Tween = create_tween()
	tween.tween_property(ghost, "position:x", place.x + 1.4, 0.2)
	tween.parallel().tween_property(ghost, "position:z", place.z + 0.3, 0.2)
	await tween.finished
	_burst(target, Color("4fe0c0"))
	var home: Vector3 = _ghost_place(index)
	var back: Tween = ghost.create_tween()
	back.tween_property(ghost, "position:x", home.x, 0.25)
	back.parallel().tween_property(ghost, "position:z", home.z, 0.25)


func _pause(seconds: float) -> void:
	await get_tree().create_timer(seconds).timeout
