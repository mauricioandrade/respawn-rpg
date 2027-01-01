extends GutTest
## O que é próprio da região 3: portão da Diretoria, cenário de batalha, baú, acampamento e rotas.

const SAVES: String = "user://test_region_three_saves"
const DESERT_STAGE: String = "res://scenes/battle/battle_deserto.tscn"
const LINE: Array[String] = ["room_3a", "room_3b", "room_3c", "room_3d", "room_3e", "room_3f", "room_3g"]
const FAST: float = 20.0
const TALK_TIMEOUT: float = 30.0
## Herói, ponto da entrada na 3D, verbo, sala, objeto da lição e habilidade.
const ROUTES: Array[Array] = [
	["dodo", "Valves", "Empurrar", "room_3h", "Board", &"livro_aberto"],
	["anderson", "Valves", "Pingar óleo", "room_3h", "Board", &"modo_rascunho"],
	["pedro", "Valves", "Levantar", "room_3h", "Board", &"carga_maxima"],
	["binga", "Well", "Queimar", "room_3i", "Anvil", &"tanque_cheio"],
	["gustavo", "Well", "Atirar", "room_3i", "Anvil", &"fiado"],
	["rael", "Well", "Serrar", "room_3i", "Anvil", &"serra_quente"],
	["daniel", "Storm", "Mandar o espírito", "room_3j", "Trunk", &"duo"],
	["serginho", "Storm", "Empilhar", "room_3j", "Trunk", &"reposicao"],
	["mauricio", "Storm", "Embargar", "room_3j", "Trunk", &"habeas_corpus"],
]
const WAYS: Array[String] = ["Valves", "Well", "Storm"]


func before_each() -> void:
	# Nada aqui grava no save de verdade.
	GameState.saves = SaveRepository.new(SAVES)
	GameState.achievements = AchievementRepository.new(SAVES + "/conquistas.json")
	GameState.bestiary = BestiaryRepository.new(SAVES + "/criaturas.json")
	DirAccess.make_dir_recursive_absolute(SAVES)
	GameState.begin(load("res://data/heroes/binga.tres"), load("res://data/modes/aventura.tres"))


func after_each() -> void:
	Engine.time_scale = 1.0
	GameState.reset()
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)
	GameState.achievements = AchievementRepository.new(GameState.ACHIEVEMENTS_FILE)
	GameState.bestiary = BestiaryRepository.new(GameState.BESTIARY_FILE)
	for file: String in DirAccess.get_files_at(SAVES):
		DirAccess.remove_absolute(SAVES.path_join(file))
	DirAccess.remove_absolute(SAVES)


## Como no jogo, com as saídas ligadas.
func _open(id: String) -> Room:
	var room: Room = (load(WorldRooms.path(id)) as PackedScene).instantiate()
	add_child_autofree(room)
	return room


func test_back_gate_opens_only_after_the_principal() -> void:
	var closed := _open("room_2g")
	assert_false((closed.get_node("Exits/Desert") as RoomExit).monitoring)
	assert_true((closed.get_node("ExaminePoints/BackGate") as ExaminePoint).is_active)
	GameState.progress.clear(&"2g_diretora")
	var open := _open("room_2g")
	var exit: RoomExit = open.get_node("Exits/Desert")
	assert_true(exit.monitoring)
	assert_eq(exit.destination(), WorldRooms.path("room_3a"))
	assert_false((open.get_node("ExaminePoints/BackGate") as ExaminePoint).is_active)


func test_rooms_are_connected_both_ways() -> void:
	for i: int in LINE.size():
		var room := _open(LINE[i])
		var left: RoomExit = room.get_node("Exits/Left")
		var before: String = LINE[i - 1] if i > 0 else "room_2g"
		assert_eq(left.destination(), WorldRooms.path(before), LINE[i])
		assert_not_null(_open(before).get_node_or_null("Spawns/%s" % left.target_spawn), LINE[i])
		if i < LINE.size() - 1:
			assert_eq((room.get_node("Exits/Right") as RoomExit).destination(), WorldRooms.path(LINE[i + 1]), LINE[i])


func test_battles_in_the_desert_use_its_scenery() -> void:
	assert_true(ResourceLoader.exists(DESERT_STAGE))
	for id: String in LINE:
		var room := _open(id)
		if room.get_node("Encounters").get_child_count() > 0:
			assert_eq(room.battle_stage, DESERT_STAGE, id)


func test_overturned_tank_is_a_camp_with_a_shop() -> void:
	var room := _open("room_3e")
	assert_eq(GameState.progress.camp, &"room_3e")
	assert_not_null(room.get_node_or_null("Spawns/%s" % SceneRouter.CAMP_SPAWN))
	GameState.progress.clear(&"3e_cogu")
	(room.get_node("ExaminePoints/Vendor") as ExaminePoint).used.emit()
	assert_true((room.get_node("ShopUI") as ShopUI).visible)


func test_battles_on_the_routes_use_the_desert_scenery() -> void:
	for id: String in ["room_3h", "room_3i", "room_3j"]:
		assert_eq(_open(id).battle_stage, DESERT_STAGE, id)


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
	var crossroads: Room = WorldRooms.quiet("room_3d")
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
	var again: Room = WorldRooms.quiet("room_3d")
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


func test_worm_teaches_the_floor_and_the_boss_closes_the_region() -> void:
	for id: String in ["room_3b", "room_3g"]:
		var room := _open(id)
		assert_not_null(room.opening, id)
		assert_not_null(room.closing, id)
		var ids: Array = room.get_node("Encounters").get_children().map(func(e: Encounter) -> StringName: return e.id)
		assert_true(room.closing_encounter in ids, id)
