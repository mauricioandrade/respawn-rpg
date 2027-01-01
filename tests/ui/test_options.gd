extends GutTest
## Tela de opções: pausa o jogo, muda os canais de som e guarda a escolha.

const PATH: String = "user://test_opcoes_tela.json"


func before_each() -> void:
	Settings.load_from(PATH)


func after_each() -> void:
	if Options.visible:
		Options.close()
	Options.leave = Options._leave
	if FileAccess.file_exists(PATH):
		DirAccess.remove_absolute(PATH)
	Settings.load_from(Settings.PATH)


func _press(action: StringName) -> void:
	var event := InputEventAction.new()
	event.action = action
	event.pressed = true
	Options.get_viewport().push_input(event)


func _bus(bus: StringName) -> int:
	return AudioServer.get_bus_index(bus)


func _press_escape() -> void:
	var key := InputEventKey.new()
	key.physical_keycode = KEY_ESCAPE
	key.pressed = true
	Options.get_viewport().push_input(key)


func test_escape_opens_pauses_and_closes() -> void:
	_press_escape()
	assert_true(Options.visible)
	assert_true(get_tree().paused)
	_press_escape()
	assert_false(Options.visible)
	assert_false(get_tree().paused)


func test_escape_belongs_to_the_open_menu_first() -> void:
	var select: HeroSelect = (load("res://scenes/ui/hero_select.tscn") as PackedScene).instantiate()
	var returned: Array[bool] = []
	select.return_to_title = func() -> void: returned.append(true)
	add_child_autofree(select)
	_press_escape()
	assert_eq(returned.size(), 1)
	assert_false(Options.visible)


func test_arrows_change_the_volume_and_it_is_remembered() -> void:
	var music: float = AudioServer.get_bus_volume_db(_bus(AudioBus.MUSIC_BUS))
	var effects: float = AudioServer.get_bus_volume_db(_bus(AudioBus.BUS))
	Options.open()
	for i: int in 5:
		_press(&"move_left")
	assert_almost_eq(AudioServer.get_bus_volume_db(_bus(AudioBus.MUSIC_BUS)), music + linear_to_db(0.5), 0.01)
	assert_eq(AudioServer.get_bus_volume_db(_bus(AudioBus.BUS)), effects, "os efeitos não mudam")
	assert_eq(SettingsData.read(PATH).music, 5)
	for i: int in 5:
		_press(&"move_left")
	assert_true(AudioServer.is_bus_mute(_bus(AudioBus.MUSIC_BUS)))
	_press(&"move_right")
	assert_false(AudioServer.is_bus_mute(_bus(AudioBus.MUSIC_BUS)))


func test_the_place_has_its_own_volume() -> void:
	var music: float = AudioServer.get_bus_volume_db(_bus(AudioBus.MUSIC_BUS))
	var place: float = AudioServer.get_bus_volume_db(_bus(AudioBus.AMBIENCE_BUS))
	Options.open()
	for action: StringName in [&"move_down", &"move_down", &"move_left", &"move_left"]:
		_press(action)
	assert_eq(SettingsData.read(PATH).ambience, 8)
	assert_eq(SettingsData.read(PATH).effects, 10)
	assert_almost_eq(AudioServer.get_bus_volume_db(_bus(AudioBus.AMBIENCE_BUS)), place + linear_to_db(0.8), 0.01)
	assert_eq(AudioServer.get_bus_volume_db(_bus(AudioBus.MUSIC_BUS)), music)


func test_leaving_is_only_offered_on_the_map() -> void:
	Options.open()
	assert_does_not_have(Options._texts(), "Sair para o início")
	Options.close()
	var old: Node = get_tree().current_scene
	var room: Room = WorldRooms.quiet("room_1b")
	get_tree().root.add_child(room)
	get_tree().current_scene = room
	var left: Array[bool] = []
	Options.leave = func() -> void: left.append(true)
	Options.open()
	for action: StringName in [&"move_up", &"ui_accept"]:
		_press(action)
	assert_eq(left.size(), 1)
	assert_false(get_tree().paused)
	get_tree().current_scene = old
	room.free()


func test_fullscreen_key_is_remembered() -> void:
	var key := InputEventKey.new()
	key.keycode = KEY_F11
	key.pressed = true
	Options.get_viewport().push_input(key)
	assert_true(Settings.data.is_fullscreen)
	assert_true(SettingsData.read(PATH).is_fullscreen)
	Options.get_viewport().push_input(key)
	assert_false(SettingsData.read(PATH).is_fullscreen)


func test_the_help_fits_the_panel() -> void:
	var label: Label = Options.get_node("Panel/Details")
	for text: String in OptionsUI.DETAILS:
		var width: float = label.get_theme_font("font").get_string_size(
			text, HORIZONTAL_ALIGNMENT_LEFT, -1, label.get_theme_font_size("font_size")
		).x
		assert_lte(width, 248.0, text)


func test_the_battle_speed_is_remembered() -> void:
	Options.open()
	for i: int in OptionsUI.Row.BATTLE_SPEED:
		_press(&"move_down")
	_press(&"move_right")
	assert_true(SettingsData.read(PATH).has_fast_battles)
	assert_string_contains(Options._texts()[OptionsUI.Row.BATTLE_SPEED], "2x")
	_press(&"ui_accept")
	assert_false(SettingsData.read(PATH).has_fast_battles)


func test_the_timed_press_starts_on_and_can_be_turned_off() -> void:
	assert_true(Settings.data.has_timed_press)
	Options.open()
	for i: int in OptionsUI.Row.TIMED_PRESS:
		_press(&"move_down")
	_press(&"move_right")
	assert_false(SettingsData.read(PATH).has_timed_press)
	assert_string_contains(Options._texts()[OptionsUI.Row.TIMED_PRESS], "não")


## Cada opção tem a sua ajuda, e todas as linhas cabem antes dela.
func test_every_row_fits_above_the_help() -> void:
	assert_eq(OptionsUI.DETAILS.size(), OptionsUI.Row.size())
	var list: Control = Options.get_node("Panel/List")
	var help: Control = Options.get_node("Panel/Details")
	assert_lte(list.position.y + OptionsUI.Row.size() * RowList.ROW, help.position.y)
