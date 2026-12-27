extends GutTest
## O que é próprio da região 3: portão da Diretoria, cenário de batalha, baú, acampamento e caminhos fechados.

const SAVES: String = "user://test_region_three_saves"
const DESERT_STAGE: String = "res://scenes/battle/battle_deserto.tscn"
const LINE: Array[String] = ["room_3a", "room_3b", "room_3c", "room_3d", "room_3e", "room_3f", "room_3g"]


func before_each() -> void:
	# Nada aqui grava no save de verdade.
	GameState.saves = SaveRepository.new(SAVES)
	DirAccess.make_dir_recursive_absolute(SAVES)
	GameState.begin(load("res://data/heroes/binga.tres"), load("res://data/modes/aventura.tres"))


func after_each() -> void:
	GameState.reset()
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)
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
	(room.get_node("ExaminePoints/Vendor") as ExaminePoint).used.emit()
	assert_true((room.get_node("ShopUI") as ShopUI).visible)


func test_the_three_side_ways_are_visible_and_closed() -> void:
	var room := _open("room_3d")
	for id: String in ["Valves", "Well", "Storm"]:
		assert_not_null((room.get_node("ExaminePoints/" + id) as ExaminePoint).data, id)
	assert_eq(room.get_node("Exits").get_child_count(), 2)


func test_worm_teaches_the_floor_and_the_boss_closes_the_region() -> void:
	for id: String in ["room_3b", "room_3g"]:
		var room := _open(id)
		assert_not_null(room.opening, id)
		assert_not_null(room.closing, id)
		var ids: Array = room.get_node("Encounters").get_children().map(func(e: Encounter) -> StringName: return e.id)
		assert_true(room.closing_encounter in ids, id)
