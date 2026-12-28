extends GutTest
## O que é próprio da região 5: passagem do espelho, cenário de batalha, fogueira, mural e a Ala da Guarda.

const SAVES: String = "user://test_region_five_saves"
const CASTLE_STAGE: String = "res://scenes/battle/battle_castelo.tscn"
const LINE: Array[String] = ["room_5a", "room_5e", "room_5f", "room_5g", "room_5h"]
const NOTES: int = 8


func before_each() -> void:
	# Nada aqui grava no save de verdade.
	GameState.saves = SaveRepository.new(SAVES)
	DirAccess.make_dir_recursive_absolute(SAVES)
	_begin(&"binga")


func after_each() -> void:
	GameState.reset()
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)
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


func test_mirror_becomes_a_way_only_after_the_rival() -> void:
	var closed := _open("room_4g")
	assert_false((closed.get_node("Exits/Castle") as RoomExit).monitoring)
	assert_true((closed.get_node("ExaminePoints/Mirror") as ExaminePoint).is_active)
	assert_true((closed.get_node("Props/CastleGate/BarMirror") as Node3D).visible)
	GameState.progress.clear(&"4g_rival")
	var open := _open("room_4g")
	var exit: RoomExit = open.get_node("Exits/Castle")
	assert_true(exit.monitoring)
	assert_eq(exit.destination(), WorldRooms.path("room_5a"))
	assert_false((open.get_node("ExaminePoints/Mirror") as ExaminePoint).is_active)
	assert_false((open.get_node("Props/CastleGate/BarMirror") as Node3D).visible, "agora ele mostra o castelo")


func test_rooms_are_connected_both_ways() -> void:
	for i: int in LINE.size():
		var room := _open(LINE[i])
		var left: RoomExit = room.get_node("Exits/Left")
		var before: String = LINE[i - 1] if i > 0 else "room_4g"
		assert_eq(left.destination(), WorldRooms.path(before), LINE[i])
		assert_not_null(_open(before).get_node_or_null("Spawns/%s" % left.target_spawn), LINE[i])
		# A última porta fica na parede do fundo.
		if i < LINE.size() - 2:
			assert_eq((room.get_node("Exits/Right") as RoomExit).destination(), WorldRooms.path(LINE[i + 1]), LINE[i])


func test_battles_in_the_castle_use_its_scenery() -> void:
	assert_true(ResourceLoader.exists(CASTLE_STAGE))
	for id: String in LINE:
		assert_eq(_open(id).battle_stage, CASTLE_STAGE, id)


func test_camp_is_between_the_two_wings() -> void:
	var room := _open("room_5f")
	assert_eq(GameState.progress.camp, &"room_5f")
	assert_not_null(room.get_node_or_null("Spawns/%s" % SceneRouter.CAMP_SPAWN))
	assert_true((room.get_node("ExaminePoints/Vendor") as ExaminePoint).used.has_connections())
	assert_not_null(_open("room_5h").get_node_or_null("Spawns/%s" % SceneRouter.CAMP_SPAWN), "outra na porta do general")
	for id: String in ["room_5e", "room_5g"]:
		assert_null(_open(id).get_node_or_null("Props/Campfire"), id)
	assert_eq(_open("room_5g").get_node("Encounters").get_child_count(), 3)


func test_board_talks_every_time() -> void:
	var room := _open("room_5f")
	var interface: DialogueUI = room.get_node("DialogueUI")
	for time: int in 2:
		(room.get_node("ExaminePoints/Notes") as ExaminePoint).used.emit()
		assert_true(interface.is_playing, "vez %d" % (time + 1))
		var event := InputEventAction.new()
		event.action = &"interact"
		event.pressed = true
		while interface.is_playing:
			interface.call("_unhandled_input", event)
		await wait_process_frames(2)
		assert_false(room.hero.is_busy())


func test_board_has_the_notes_of_the_other_eight(hero: StringName = use_parameters(WorldRooms.HEROES)) -> void:
	var board: DialogueData = load("res://data/dialogues/5f_mural.tres")
	var own: String = (load("res://data/heroes/%s.tres" % hero) as HeroData).display_name.get_slice(" ", 0)
	# A primeira fala apresenta o mural e a última é o comentário do herói.
	var notes: Array = board.lines_for(hero).slice(1, -1)
	assert_eq(notes.size(), NOTES)
	for note: DialogueLine in notes:
		assert_false(note.text_for(hero).begins_with(own + ":"), note.text_for(hero))


func test_general_door_opens_after_the_manager() -> void:
	var closed := _open("room_5g")
	assert_false((closed.get_node("Exits/General") as RoomExit).monitoring)
	assert_true((closed.get_node("Props/GeneralGate/BarDoor") as Node3D).visible)
	GameState.progress.clear(&"5g_gerente")
	var open := _open("room_5g")
	var exit: RoomExit = open.get_node("Exits/General")
	assert_true(exit.monitoring)
	assert_eq(exit.destination(), WorldRooms.path("room_5h"))
	assert_false((open.get_node("Props/GeneralGate/BarDoor") as Node3D).visible)


func test_each_hero_meets_the_own_general_in_the_own_room(hero: StringName = use_parameters(WorldRooms.HEROES)) -> void:
	_begin(hero)
	var room := _open("room_5h")
	await wait_process_frames(2)
	var foes: Array[EnemyData] = (room.get_node("Encounters/General") as Encounter).enemies
	assert_eq(foes.size(), 1)
	assert_true(foes[0].is_boss)
	var used: Array[String] = []
	for other: StringName in WorldRooms.HEROES:
		if other != hero:
			_begin(other)
			used.append((_open("room_5h").get_node("Encounters/General") as Encounter).enemies[0].display_name)
	assert_does_not_have(used, foes[0].display_name, "um general por herói")
	var decor: Node = room.get_node("Props/Decor")
	assert_eq(decor.get_child_count(), 1)
	assert_eq(decor.get_child(0).name, hero)
	assert_gt(decor.get_child(0).get_child_count(), 2)
