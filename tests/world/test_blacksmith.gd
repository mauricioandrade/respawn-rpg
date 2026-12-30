extends GutTest
## O Téo na fogueira: o encontro, as frases soltas e o que ele faz enquanto espera.

const SAVES: String = "user://test_blacksmith"
const FAST: float = 20.0
const CAMPS: Array[String] = ["2e", "3e", "4e", "5f"]
const LINE_LIMIT: int = 120


func before_each() -> void:
	GameState.saves = SaveRepository.new(SAVES)
	GameState.achievements = AchievementRepository.new(SAVES + "/conquistas.json")
	DirAccess.make_dir_recursive_absolute(SAVES)
	GameState.begin(load("res://data/heroes/binga.tres"), load("res://data/modes/aventura.tres"))


func after_each() -> void:
	Engine.time_scale = 1.0
	GameState.reset()
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)
	GameState.achievements = AchievementRepository.new(GameState.ACHIEVEMENTS_FILE)
	for file: String in DirAccess.get_files_at(SAVES):
		DirAccess.remove_absolute(SAVES.path_join(file))
	DirAccess.remove_absolute(SAVES)


func _open(id: String) -> Room:
	var room: Room = WorldRooms.quiet("room_" + id)
	add_child_autofree(room)
	return room


func _smith(room: Room) -> Blacksmith:
	return room.get_node("Props/Smith")


## Passa a conversa inteira.
func _finish_talk(room: Room) -> void:
	var interface: DialogueUI = room.get_node("DialogueUI")
	var event := InputEventAction.new()
	event.action = &"interact"
	event.pressed = true
	Engine.time_scale = FAST
	for i: int in 2000:
		if not interface.is_playing:
			break
		interface.call("_unhandled_input", event)
		await wait_process_frames(1)
	assert_false(interface.is_playing)
	Engine.time_scale = 1.0


func test_meeting_happens_once_in_the_whole_campaign() -> void:
	var room := _open("2e")
	_smith(room).point.used.emit()
	await _finish_talk(room)
	assert_true(GameState.progress.is_cleared(Blacksmith.MET))
	assert_eq(_smith(room)._next_chat, 0, "foi o encontro, não uma frase solta")
	var other := _open("3e")
	_smith(other).point.used.emit()
	await _finish_talk(other)
	assert_eq(_smith(other)._next_chat, 1)


func test_every_hero_has_an_answer_and_every_line_fits() -> void:
	for id: String in CAMPS:
		var smith := _smith(_open(id))
		assert_gt(smith.chats.size(), 1, id)
		for hero: StringName in WorldRooms.HEROES:
			assert_eq(smith.meeting.lines_for(hero).size(), smith.meeting.lines.size(), hero)
			for dialogue: DialogueData in smith.chats + ([smith.meeting] as Array[DialogueData]):
				for line: DialogueLine in dialogue.lines_for(hero):
					assert_between(line.text_for(hero).length(), 1, LINE_LIMIT, line.text_for(hero))


func test_works_alone_and_stops_for_whoever_is_near() -> void:
	var room := _open("2e")
	var smith := _smith(room)
	for is_near: bool in [false, true]:
		room.hero.global_position = smith.global_position + Vector3.RIGHT * (1.5 if is_near else 9.0)
		var seen: Array[int] = []
		for i: int in 80:
			smith._process(0.1)
			if smith._sprite.frame not in seen:
				seen.append(smith._sprite.frame)
		assert_eq(Blacksmith.STRUCK in seen, not is_near)
		assert_eq(Blacksmith.PALM in seen, is_near)
