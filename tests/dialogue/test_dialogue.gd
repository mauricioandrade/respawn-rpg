extends GutTest
## Todas as conversas cabem na caixa, e a tela passa fala por fala.

const HEROES: Array[StringName] = [&"binga", &"dodo", &"daniel", &"gustavo", &"serginho", &"rael", &"mauricio", &"anderson", &"pedro"]
const FOLDER: String = "res://data/dialogues"
const TEXT_LINES: int = 3


func after_each() -> void:
	GameState.reset()


func _open() -> DialogueUI:
	var interface: DialogueUI = (load("res://scenes/ui/dialogue_ui.tscn") as PackedScene).instantiate()
	add_child_autofree(interface)
	return interface


func _press(interface: DialogueUI) -> void:
	var event := InputEventAction.new()
	event.action = &"interact"
	event.pressed = true
	interface._unhandled_input(event)


func _line(text: String, hero_texts: Dictionary[StringName, String] = {}) -> DialogueLine:
	var line := DialogueLine.new()
	line.text = text
	line.hero_texts = hero_texts
	return line


func test_every_line_fits() -> void:
	var box: DialogueBox = _open().get_node("Box")
	var label: Label = box.get_node("Text")
	for file: String in ResourceLoader.list_directory(FOLDER):
		var dialogue: DialogueData = load(FOLDER.path_join(file))
		for hero: StringName in _speakers(file):
			assert_gt(dialogue.lines_for(hero).size(), 0, "%s sem falas para %s" % [file, hero])
			for line: DialogueLine in dialogue.lines_for(hero):
				box.show_hero(load("res://data/heroes/binga.tres"), false, line.text_for(hero))
				assert_lte(label.get_line_count(), TEXT_LINES, line.text_for(hero))


## Quem ouve a conversa. As da sala dividida por três heróis só existem para os três.
func _speakers(file: String) -> Array[StringName]:
	const DOORS: Dictionary[String, String] = {
		"2d_biblioteca.tres": "room_2h", "2d_laboratorio.tres": "room_2i", "2d_quadra.tres": "room_2j",
		"3d_valvulas.tres": "room_3h", "3d_poco.tres": "room_3i", "3d_tempestade.tres": "room_3j",
		"4d_arquivo.tres": "room_4h", "4d_elevador.tres": "room_4i", "4d_portaria.tres": "room_4j",
		"5a_portao.tres": "room_5b", "5a_fornalhas.tres": "room_5c", "5a_cripta.tres": "room_5d",
	}
	return WorldRooms.visitors(DOORS.get(file, "room_" + file.get_slice("_", 0)) if not file.begins_with("1") else "")


func test_hero_text_replaces_the_common_one() -> void:
	var dialogue := DialogueData.new()
	dialogue.lines = [_line("comum", {&"dodo": "do Dodo"}), _line("", {&"binga": "só do Binga"})]
	assert_eq(dialogue.lines_for(&"binga").size(), 2)
	assert_eq(dialogue.lines_for(&"dodo").size(), 1)
	assert_eq(dialogue.lines[0].text_for(&"dodo"), "do Dodo")
	assert_eq(dialogue.lines[0].text_for(&"daniel"), "comum")


func test_plays_line_by_line_until_the_end() -> void:
	var interface := _open()
	var dialogue := DialogueData.new()
	dialogue.lines = [_line("primeira"), _line("segunda")]
	interface.play(dialogue)
	var text: Label = interface.get_node("Box/Text")
	assert_eq(text.text, "primeira")
	_press(interface)
	assert_eq(text.text, "primeira", "o primeiro toque só completa a fala")
	_press(interface)
	assert_eq(text.text, "segunda")
	_press(interface)
	_press(interface)
	assert_false(interface.is_playing)
	assert_false((interface.get_node("Box") as Control).visible)


func test_opening_of_the_first_room_plays_once() -> void:
	var room: Room = (load("res://scenes/world/room_1a.tscn") as PackedScene).instantiate()
	add_child_autofree(room)
	var interface: DialogueUI = room.get_node("DialogueUI")
	room.begin_visit()
	assert_true(interface.is_playing)
	assert_true(room.hero.is_busy())
	while interface.is_playing:
		_press(interface)
	assert_false(room.hero.is_busy())
	room.begin_visit()
	assert_false(interface.is_playing)
