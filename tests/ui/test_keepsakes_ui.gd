extends GutTest
## Tela das lembranças na fogueira.

const DIRECTORY: String = "user://test_lembrancas_tela"

var _screen: KeepsakesUI


func before_each() -> void:
	GameState.endings = EndingRepository.new(DIRECTORY + "/finais.json")
	GameState.begin(load("res://data/heroes/binga.tres"), load("res://data/modes/aventura.tres"))
	_screen = (load("res://scenes/ui/keepsakes_ui.tscn") as PackedScene).instantiate()
	add_child_autofree(_screen)


func after_each() -> void:
	GameState.reset()
	GameState.endings = EndingRepository.new(GameState.ENDINGS_FILE)
	DirAccess.remove_absolute(DIRECTORY + "/finais.json")
	DirAccess.remove_absolute(DIRECTORY)


func _details() -> Label:
	return _screen.get_node("Panel/Details")


func test_locked_ones_say_how_to_get_them() -> void:
	_screen.open()
	assert_eq(_details().text, KeepsakesUI.OWN_HINT)
	_screen._on_pointed(1)
	assert_string_contains(_details().text, "Dodo")


func test_choosing_twice_takes_and_leaves() -> void:
	GameState.progress.clear(GameState.KEEPSAKE_FOUND)
	_screen.open()
	_screen._on_chosen(0)
	assert_eq(GameState.progress.keepsake, GameState.own_keepsake())
	_screen._on_chosen(0)
	assert_null(GameState.progress.keepsake)


func test_every_text_fits() -> void:
	GameState.progress.clear(GameState.KEEPSAKE_FOUND)
	var record := EndingRecord.new()
	for id: StringName in GameState.CONFIG.heroes_to_finish:
		record.add(id, &"ficar")
	GameState.endings.write(record)
	_screen.open()
	await wait_process_frames(2)
	for i: int in GameState.CONFIG.keepsakes.size():
		_screen._on_pointed(i)
		assert_lte(_details().get_line_count() * _details().get_line_height(), int(_details().size.y), str(i))
