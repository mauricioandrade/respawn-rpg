extends GutTest
## O que é próprio da região 2: portão depois do chefe, cenário de batalha, baú, filial e final.

const SAVES: String = "user://test_region_two_saves"
const SCHOOL_STAGE: String = "res://scenes/battle/battle_escola.tscn"


func before_each() -> void:
	# Nada aqui grava no save de verdade.
	GameState.saves = SaveRepository.new(SAVES)
	DirAccess.make_dir_recursive_absolute(SAVES)
	GameState.begin(load("res://data/heroes/binga.tres"), load("res://data/modes/aventura.tres"))


func after_each() -> void:
	Engine.time_scale = 1.0
	GameState.reset()
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)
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
	for id: String in ["room_2c", "room_2d", "room_2e", "room_2f", "room_2g"]:
		assert_eq(_open(id).battle_stage, SCHOOL_STAGE, id)
	for id: String in ["room_1b", "room_2b"]:
		assert_eq(_open(id).battle_stage, BattleRequest.DEFAULT_STAGE, id)
	assert_true(ResourceLoader.exists(SCHOOL_STAGE))


func test_teachers_room_is_a_camp_with_a_shop() -> void:
	var room := _open("room_2e")
	assert_eq(GameState.progress.camp, &"room_2e")
	assert_not_null(room.get_node_or_null("Spawns/%s" % SceneRouter.CAMP_SPAWN))
	(room.get_node("ExaminePoints/Vendor") as ExaminePoint).used.emit()
	assert_true((room.get_node("ShopUI") as ShopUI).visible)


func test_closed_doors_only_get_a_comment() -> void:
	var room := _open("room_2d")
	for id: String in ["Library", "Laboratory", "Court"]:
		assert_not_null((room.get_node("ExaminePoints/" + id) as ExaminePoint).data, id)


func test_boss_and_first_inspector_close_with_a_talk() -> void:
	for id: String in ["room_2b", "room_2g"]:
		var room := _open(id)
		assert_not_null(room.closing, id)
		var ids: Array = room.get_node("Encounters").get_children().map(func(e: Encounter) -> StringName: return e.id)
		assert_true(room.closing_encounter in ids, id)
