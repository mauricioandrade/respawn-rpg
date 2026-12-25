extends GutTest
## Joga lutas inteiras pela tela, com a animação acelerada.

const FAST: float = 25.0
const TIMEOUT: int = 6000
const HEROES: Array[StringName] = [&"dodo", &"binga", &"daniel"]

var _left: Array = []


func before_each() -> void:
	Engine.time_scale = FAST
	_left = []


func after_each() -> void:
	Engine.time_scale = 1.0
	GameState.hero = null
	GameState.mode = null
	GameState.battle = null


func _open(hero: StringName, enemies: Array[EnemyData], mode: String = "aventura") -> BattleScene:
	GameState.hero = load("res://data/heroes/%s.tres" % hero)
	GameState.mode = load("res://data/modes/%s.tres" % mode)
	GameState.battle = BattleRequest.new(enemies, "res://scenes/world/room_1a.tscn", Vector3.ZERO)
	var scene: BattleScene = (load("res://scenes/battle/battle.tscn") as PackedScene).instantiate()
	scene.leave = func(outcome: Battle.Outcome) -> void: _left = [outcome]
	scene.leave_defeated = func() -> void: _left = [Battle.Outcome.DEFEAT]
	add_child_autofree(scene)
	return scene


func _enemy(id: String, life: float = 0.0) -> EnemyData:
	var enemy: EnemyData = (load("res://data/enemies/%s.tres" % id) as EnemyData).duplicate()
	if life > 0.0:
		enemy.life = life
	return enemy


func _press(node: Node, action: StringName) -> void:
	var event := InputEventAction.new()
	event.action = action
	event.pressed = true
	node.call("_unhandled_input", event)


## Escolhe sempre a opção pedida do menu e confirma as telas de fim.
func _play(scene: BattleScene, option: int) -> void:
	var interface: BattleUI = scene.get_node("BattleUI")
	for i: int in TIMEOUT:
		await get_tree().process_frame
		if not _left.is_empty():
			return
		if (interface.get_node("Screen/Ending") as Control).visible:
			_press(interface, &"ui_accept")
		elif interface.menu.visible:
			for step: int in option:
				_press(interface.menu, &"move_down")
			_press(interface.menu, &"ui_accept")
			# Com mais de um inimigo, a segunda confirmação escolhe o alvo.
			if interface.menu.visible:
				_press(interface.menu, &"ui_accept")


func test_each_hero_wins_by_attacking(hero: StringName = use_parameters(HEROES)) -> void:
	var scene := _open(hero, [_enemy("corvo_ladrao", 20.0), _enemy("gosma_de_musgo", 20.0)])
	await _play(scene, 0)
	assert_eq(_left, [Battle.Outcome.VICTORY])


func test_flee_leaves_the_battle() -> void:
	await _play(_open(&"binga", [_enemy("gosma_de_musgo")]), 4)
	assert_eq(_left, [Battle.Outcome.FLED])


func test_defeat_goes_back_to_last_save() -> void:
	var enemy := _enemy("lobo_cinzento", 9999.0)
	enemy.attack = 9999.0
	await _play(_open(&"binga", [enemy]), 0)
	assert_eq(_left, [Battle.Outcome.DEFEAT])


func test_cannot_flee_from_the_boar() -> void:
	var scene := _open(&"dodo", [_enemy("javali_de_musgo")])
	var menu: BattleMenu = (scene.get_node("BattleUI") as BattleUI).menu
	while not menu.visible:
		await get_tree().process_frame
	for step: int in 4:
		_press(menu, &"move_down")
	_press(menu, &"ui_accept")
	assert_true(menu.visible, "a opção não faz nada")
	assert_eq(scene.battle.turn, 1)


func test_shown_life_matches_the_rules() -> void:
	var scene := _open(&"daniel", [_enemy("lobo_cinzento")])
	var interface: BattleUI = scene.get_node("BattleUI")
	for action: int in 4:
		while not interface.menu.visible:
			await get_tree().process_frame
		_press(interface.menu, &"ui_accept")
	while not interface.menu.visible:
		await get_tree().process_frame
	assert_almost_eq(interface.status._values[0].x, scene.battle.hero.life, 0.01)
	assert_eq(interface.status._values[2].x, float(scene.battle.hero.gauge))


func test_every_skill_and_enemy_is_ready_for_the_screen() -> void:
	for folder: String in ["skills", "enemies"]:
		for file: String in ResourceLoader.list_directory("res://data/%s" % folder):
			var resource: Resource = load("res://data/%s/%s" % [folder, file])
			if resource is SkillData:
				assert_ne((resource as SkillData).display_name, "", file)
				assert_ne((resource as SkillData).description, "", file)
			else:
				assert_not_null((resource as EnemyData).battle_sheet, file)
				assert_gt((resource as EnemyData).moves.size(), 0, file)
