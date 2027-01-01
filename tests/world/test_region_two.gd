extends GutTest
## O que é próprio da região 2: portão depois do chefe, cenário de batalha, baú, filial e final.

const SAVES: String = "user://test_region_two_saves"
const SCHOOL_STAGE: String = "res://scenes/battle/battle_escola.tscn"
const FAST: float = 20.0
const TALK_TIMEOUT: float = 30.0
## Herói, ponto da porta na 2D, verbo, sala, objeto da lição e habilidade.
const ROUTES: Array[Array] = [
	["dodo", "Library", "Empurrar", "room_2h", "Lectern", &"prova_surpresa"],
	["mauricio", "Library", "Ler o mandado", "room_2h", "Lectern", &"recurso_negado"],
	["daniel", "Library", "Mandar o espírito", "room_2h", "Lectern", &"suporte"],
	["binga", "Laboratory", "Queimar", "room_2i", "Kit", &"barreira_de_calor"],
	["anderson", "Laboratory", "Pingar solvente", "room_2i", "Kit", &"atolamento"],
	["rael", "Laboratory", "Serrar", "room_2i", "Kit", &"coracao_partido"],
	["pedro", "Court", "Levantar", "room_2j", "Board", &"carta_marcada"],
	["serginho", "Court", "Empilhar", "room_2j", "Board", &"vencido"],
	["gustavo", "Court", "Atirar", "room_2j", "Board", &"passa_o_pix"],
]
const DOORS: Array[String] = ["Library", "Laboratory", "Court"]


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


func _open(id: String) -> Room:
	var room: Room = WorldRooms.quiet(id)
	add_child_autofree(room)
	return room


func test_village_gate_opens_only_after_the_boar() -> void:
	# A sala parada desliga a saída, então aqui ela entra como no jogo.
	var closed: Room = (load(WorldRooms.path("room_1h")) as PackedScene).instantiate()
	add_child_autofree(closed)
	assert_false((closed.get_node("Exits/Village") as RoomExit).monitoring)
	assert_true((closed.get_node("ExaminePoints/Gate") as ExaminePoint).is_active)
	GameState.progress.clear(&"1h_javali")
	var open: Room = (load(WorldRooms.path("room_1h")) as PackedScene).instantiate()
	add_child_autofree(open)
	assert_true((open.get_node("Exits/Village") as RoomExit).monitoring)
	assert_false((open.get_node("ExaminePoints/Gate") as ExaminePoint).is_active)
	assert_false((open.get_node("Props/GateBars1/Bar1") as Node3D).visible)


func test_battles_inside_the_school_use_its_scenery() -> void:
	for id: String in ["room_2c", "room_2d", "room_2e", "room_2f", "room_2g", "room_2h", "room_2i", "room_2j"]:
		assert_eq(_open(id).battle_stage, SCHOOL_STAGE, id)
	assert_eq(_open("room_1b").battle_stage, BattleRequest.DEFAULT_STAGE)
	assert_eq(_open("room_2b").battle_stage, "res://scenes/battle/battle_vila.tscn", "o pátio luta de noite")
	assert_true(ResourceLoader.exists(SCHOOL_STAGE))


func test_teachers_room_is_a_camp_with_a_shop() -> void:
	var room := _open("room_2e")
	assert_eq(GameState.progress.camp, &"room_2e")
	assert_not_null(room.get_node_or_null("Spawns/%s" % SceneRouter.CAMP_SPAWN))
	GameState.progress.clear(&"2e_cogu")
	(room.get_node("ExaminePoints/Vendor") as ExaminePoint).used.emit()
	assert_true((room.get_node("ShopUI") as ShopUI).visible)


func _begin(hero: String) -> void:
	GameState.begin(load("res://data/heroes/%s.tres" % hero), load("res://data/modes/aventura.tres"))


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


## A caixa entrega a lembrança de quem procura, e uma vez só. Quem já leva outra não a perde.
func test_lost_and_found_holds_the_keepsake_of_each_hero() -> void:
	for keepsake: KeepsakeData in GameState.CONFIG.keepsakes:
		_begin(keepsake.owner)
		var room := _open("room_2e")
		_point(room, "LostAndFound").used.emit()
		await _finish_talk(room)
		assert_eq(GameState.progress.keepsake, keepsake)
		assert_true(GameState.progress.is_cleared(GameState.KEEPSAKE_FOUND))
		assert_false(_point(_open("room_2e"), "LostAndFound").is_active)
	var other: KeepsakeData = GameState.CONFIG.keepsakes[0]
	_begin("dodo")
	GameState.progress.carry(other)
	var again := _open("room_2e")
	_point(again, "LostAndFound").used.emit()
	await _finish_talk(again)
	assert_eq(GameState.progress.keepsake, other)


func test_each_hero_opens_one_door_and_learns_there(params: Array = use_parameters(ROUTES)) -> void:
	_begin(params[0])
	var crossroads := _open("room_2d")
	for door: String in DOORS:
		var is_his: bool = door == params[1]
		assert_eq(_point(crossroads, door).data == null, is_his, door)
		assert_false((crossroads.get_node("Exits/" + door) as RoomExit).monitoring, door)
	assert_eq(_point(crossroads, params[1]).action, params[2])
	_point(crossroads, params[1]).used.emit()
	await _finish_talk(crossroads)
	var exit: RoomExit = crossroads.get_node("Exits/" + params[1])
	assert_true(exit.monitoring)
	assert_eq(exit.destination(), WorldRooms.path(params[3]))
	var closed_door: Node3D = _open("room_2d").get_node("Props/Door%s/Door" % params[1])
	var opened: Node3D = crossroads.get_node("Props/Door%s/Door" % params[1])
	assert_almost_eq(opened.position, closed_door.position, Vector3.ONE * 0.001, "os trancos não tiram a porta do lugar")
	var again := _open("room_2d")
	assert_true((again.get_node("Exits/" + params[1]) as RoomExit).monitoring, "continua aberta na volta")
	assert_eq((again.get_node("Props/Door%s/Door" % params[1]) as Sprite3D).frame, DoorOpening.OPEN_FRAME)
	assert_eq(
		_sprites(again.get_node("Props/Door" + params[1])), _sprites(crossroads.get_node("Props/Door" + params[1])),
		"a porta aberta fica igual na volta"
	)
	var room := _open(params[3])
	assert_not_null(crossroads.get_node_or_null("Spawns/%s" % (room.get_node("Exits/Left") as RoomExit).target_spawn))
	_point(room, params[4]).used.emit()
	await _finish_talk(room)
	var known: Array = GameState.progress.known_skills().map(func(skill: SkillData) -> StringName: return skill.id)
	assert_true(params[5] in known)
	assert_true(GameState.progress.can_fuse(GameState.hero.battle.fusions[1]), "já dá para criar a segunda fusão")
	assert_false(_point(_open(params[3]), params[4]).is_active, "a lição é uma só")


## Onde está cada desenho da porta, em centésimos, para comparar sem erro de conta.
func _sprites(door: Node) -> Array:
	return door.find_children("*", "Sprite3D", false, false).filter(
		func(sprite: Node) -> bool: return not sprite.is_queued_for_deletion()
	).map(func(sprite: Sprite3D) -> Vector3i: return Vector3i(sprite.position * 100.0))


func test_boss_and_first_inspector_close_with_a_talk() -> void:
	for id: String in ["room_2b", "room_2g"]:
		var room := _open(id)
		assert_not_null(room.closing, id)
		var ids: Array = room.get_node("Encounters").get_children().map(func(e: Encounter) -> StringName: return e.id)
		assert_true(room.closing_encounter in ids, id)
