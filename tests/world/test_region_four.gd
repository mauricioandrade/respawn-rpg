extends GutTest
## O que é próprio da região 4: rotas, passagem do tanque, cenário de batalha, fogueiras, subida e o Rival de cada herói.

const SAVES: String = "user://test_region_four_saves"
const TOWER_STAGE: String = "res://scenes/battle/battle_torre.tscn"
## Herói, ponto da entrada na 4D, verbo, sala, objeto da lição e habilidade.
const ROUTES: Array[Array] = [
	["binga", "Archive", "Queimar", "room_4h", "Desk", &"bituca_acesa"],
	["anderson", "Archive", "Pingar solvente", "room_4h", "Desk", &"limpar_cabecote"],
	["gustavo", "Archive", "Atirar", "room_4h", "Desk", &"fiador"],
	["dodo", "Lift", "Escorar", "room_4i", "Panel", &"recreio"],
	["serginho", "Lift", "Empilhar", "room_4i", "Panel", &"preco_congelado"],
	["rael", "Lift", "Serrar", "room_4i", "Panel", &"ferida_aberta"],
	["daniel", "Lodge", "Mandar o espírito", "room_4j", "Counter", &"incorporar"],
	["mauricio", "Lodge", "Ler o mandado", "room_4j", "Counter", &"juros_de_mora"],
	["pedro", "Lodge", "Levantar", "room_4j", "Counter", &"superset"],
]
const WAYS: Array[String] = ["Archive", "Lift", "Lodge"]
const FAST: float = 20.0
const TALK_TIMEOUT: float = 30.0
const LINE: Array[String] = ["room_4a", "room_4b", "room_4c", "room_4d", "room_4e", "room_4f", "room_4g"]


func before_each() -> void:
	# Nada aqui grava no save de verdade.
	GameState.saves = SaveRepository.new(SAVES)
	GameState.achievements = AchievementRepository.new(SAVES + "/conquistas.json")
	GameState.bestiary = BestiaryRepository.new(SAVES + "/criaturas.json")
	DirAccess.make_dir_recursive_absolute(SAVES)
	_begin(&"binga")


func after_each() -> void:
	Engine.time_scale = 1.0
	GameState.reset()
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)
	GameState.achievements = AchievementRepository.new(GameState.ACHIEVEMENTS_FILE)
	GameState.bestiary = BestiaryRepository.new(GameState.BESTIARY_FILE)
	for file: String in DirAccess.get_files_at(SAVES):
		DirAccess.remove_absolute(SAVES.path_join(file))
	DirAccess.remove_absolute(SAVES)


func _begin(hero: StringName) -> void:
	GameState.begin(load("res://data/heroes/%s.tres" % hero), load("res://data/modes/aventura.tres"))


## Como no jogo, com as saídas ligadas.
func _open(id: String) -> Room:
	var room: Room = (load(WorldRooms.path(id)) as PackedScene).instantiate()
	add_child_autofree(room)
	return room


func test_tower_gate_opens_only_after_the_worm() -> void:
	var closed := _open("room_3g")
	assert_false((closed.get_node("Exits/Tower") as RoomExit).monitoring)
	assert_true((closed.get_node("ExaminePoints/TowerGate") as ExaminePoint).is_active)
	GameState.progress.clear(&"3g_verme")
	var open := _open("room_3g")
	var exit: RoomExit = open.get_node("Exits/Tower")
	assert_true(exit.monitoring)
	assert_eq(exit.destination(), WorldRooms.path("room_4a"))
	assert_false((open.get_node("ExaminePoints/TowerGate") as ExaminePoint).is_active)


func test_rooms_are_connected_both_ways() -> void:
	for i: int in LINE.size():
		var room := _open(LINE[i])
		var left: RoomExit = room.get_node("Exits/Left")
		var before: String = LINE[i - 1] if i > 0 else "room_3g"
		assert_eq(left.destination(), WorldRooms.path(before), LINE[i])
		assert_not_null(_open(before).get_node_or_null("Spawns/%s" % left.target_spawn), LINE[i])
		if i < LINE.size() - 1:
			assert_eq((room.get_node("Exits/Right") as RoomExit).destination(), WorldRooms.path(LINE[i + 1]), LINE[i])


func test_battles_in_the_tower_use_its_scenery() -> void:
	assert_true(ResourceLoader.exists(TOWER_STAGE))
	for id: String in LINE + (["room_4h", "room_4i", "room_4j"] as Array[String]):
		assert_eq(_open(id).battle_stage, TOWER_STAGE, id)


func test_camps_are_before_the_climb_and_before_the_rival() -> void:
	for id: String in ["room_4e", "room_4g"]:
		var room := _open(id)
		assert_eq(GameState.progress.camp, StringName(id))
		assert_not_null(room.get_node_or_null("Spawns/%s" % SceneRouter.CAMP_SPAWN), id)
	GameState.progress.clear(&"4e_cogu")
	(_open("room_4e").get_node("ExaminePoints/Vendor") as ExaminePoint).used.emit()


func test_climb_has_three_battles_and_no_camp() -> void:
	var room := _open("room_4f")
	assert_eq(room.get_node("Encounters").get_child_count(), 3)
	assert_null(room.get_node_or_null("Props/Campfire"))


func test_each_hero_meets_their_own_rival(hero: StringName = use_parameters(WorldRooms.HEROES)) -> void:
	_begin(hero)
	var rival: Encounter = _open("room_4g").get_node("Encounters/Rival")
	assert_eq(rival.enemies.size(), 1)
	assert_eq(rival.enemies[0].resource_path, "res://data/enemies/rival_%s.tres" % hero)


func test_chest_gives_coins_once() -> void:
	var room := _open("room_4d")
	var before: int = GameState.progress.coins
	(room.get_node("ExaminePoints/Chest") as ExaminePoint).used.emit()
	assert_gt(GameState.progress.coins, before)
	assert_false((_open("room_4d").get_node("ExaminePoints/Chest") as ExaminePoint).is_active)


func _point(room: Room, id: String) -> ExaminePoint:
	return room.get_node("ExaminePoints/" + id)


func _finish_talk(room: Room) -> void:
	var interface: DialogueUI = room.get_node("DialogueUI")
	Engine.time_scale = FAST
	await wait_until(func() -> bool: return interface.is_playing, TALK_TIMEOUT)
	assert_true(interface.is_playing, "ninguém falou nada")
	var event := InputEventAction.new()
	event.action = &"interact"
	event.pressed = true
	while interface.is_playing:
		interface.call("_unhandled_input", event)
	await wait_process_frames(2)
	assert_false(room.hero.is_busy())


func test_each_hero_opens_one_way_and_learns_there(params: Array = use_parameters(ROUTES)) -> void:
	GameState.begin(load("res://data/heroes/%s.tres" % params[0]), load("res://data/modes/aventura.tres"))
	var crossroads: Room = WorldRooms.quiet("room_4d")
	add_child_autofree(crossroads)
	for way: String in WAYS:
		assert_eq(_point(crossroads, way).data == null, way == params[1], way)
		assert_false((crossroads.get_node("Exits/" + way) as RoomExit).monitoring, way)
	assert_eq(_point(crossroads, params[1]).action, params[2])
	_point(crossroads, params[1]).used.emit()
	await _finish_talk(crossroads)
	var exit: RoomExit = crossroads.get_node("Exits/" + params[1])
	assert_true(exit.monitoring)
	assert_eq(exit.destination(), WorldRooms.path(params[3]))
	var again: Room = WorldRooms.quiet("room_4d")
	add_child_autofree(again)
	assert_true((again.get_node("Exits/" + params[1]) as RoomExit).monitoring, "continua aberta na volta")
	assert_eq((again.get_node("Props/Door%s/Door" % params[1]) as Sprite3D).frame, DoorOpening.OPEN_FRAME)
	var room: Room = WorldRooms.quiet(params[3])
	add_child_autofree(room)
	assert_not_null(crossroads.get_node_or_null("Spawns/%s" % (room.get_node("Exits/Left") as RoomExit).target_spawn))
	_point(room, params[4]).used.emit()
	await _finish_talk(room)
	var known: Array = GameState.progress.known_skills().map(func(skill: SkillData) -> StringName: return skill.id)
	assert_true(params[5] in known)
	var back: Room = WorldRooms.quiet(params[3])
	add_child_autofree(back)
	assert_false(_point(back, params[4]).is_active, "a lição é uma só")
