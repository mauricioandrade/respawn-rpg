extends GutTest
## Controle: o analógico vale um passo por inclinada, Start abre as opções e as dicas trocam de nome.

const PLACES: Array[StringName] = [&"move_left", &"move_right", &"move_up", &"move_down"]

var _list: RowList
var _chosen: Array[int]


func before_each() -> void:
	_chosen = []
	_list = RowList.new()
	add_child_autofree(_list)
	_list.show_rows(["a", "b", "c", "d"], [true, true, true, true])
	_list.chosen.connect(func(index: int) -> void: _chosen.append(index))


func after_each() -> void:
	if Options.visible:
		Options.close()
	_tilt(0.0, 0.0)
	Controls.device = Controls.Device.KEYBOARD


func _tilt(x: float, y: float) -> void:
	for pair: Array in [[JOY_AXIS_LEFT_X, x], [JOY_AXIS_LEFT_Y, y]]:
		var motion := InputEventJoypadMotion.new()
		motion.axis = pair[0]
		motion.axis_value = pair[1]
		get_viewport().push_input(motion)


func _button(index: JoyButton) -> void:
	for is_down: bool in [true, false]:
		var button := InputEventJoypadButton.new()
		button.button_index = index
		button.pressed = is_down
		get_viewport().push_input(button)


func _key(code: Key) -> void:
	var key := InputEventKey.new()
	key.physical_keycode = code
	key.pressed = true
	get_viewport().push_input(key)


func test_one_tilt_is_one_step() -> void:
	for y: float in [0.1, 0.4, 0.7, 0.8, 1.0, 0.95, 0.5, 0.7, 1.0]:
		_tilt(0.0, y)
	assert_eq(_list.pointed_index(), 1, "tremer com ele inclinado não anda de novo")
	_tilt(0.0, 0.0)
	_tilt(0.0, 1.0)
	assert_eq(_list.pointed_index(), 2)
	_tilt(0.0, -1.0)
	assert_eq(_list.pointed_index(), 1, "virar direto para o outro lado vale")


func test_the_diagonal_does_not_flicker() -> void:
	_tilt(0.0, 1.0)
	for x: float in [0.68, 0.72, 0.69, 0.73]:
		_tilt(x, 0.7)
	assert_eq(_list.pointed_index(), 1)


func test_a_resting_stick_does_nothing() -> void:
	_tilt(0.15, -0.3)
	assert_eq(_list.pointed_index(), 0)
	assert_eq(Controls.device, Controls.Device.KEYBOARD)


func test_pad_and_buttons_drive_a_list() -> void:
	_button(JOY_BUTTON_DPAD_DOWN)
	_button(JOY_BUTTON_A)
	assert_eq(_chosen, [1])
	var left: Array[bool] = []
	_list.cancelled.connect(func() -> void: left.append(true))
	_button(JOY_BUTTON_B)
	assert_eq(left.size(), 1)
	assert_false(Options.visible)


func test_only_start_opens_the_options() -> void:
	_list.free()
	_button(JOY_BUTTON_B)
	assert_false(Options.visible)
	_button(JOY_BUTTON_START)
	assert_true(Options.visible)
	_button(JOY_BUTTON_START)
	assert_false(Options.visible)
	_button(JOY_BUTTON_START)
	_button(JOY_BUTTON_B)
	assert_false(Options.visible, "B também sai")
	# after_each e o autofree não podem achar a lista já liberada.
	_list = null


func test_every_walking_action_has_stick_and_pad() -> void:
	for action: StringName in PLACES:
		var events: Array[InputEvent] = InputMap.action_get_events(action)
		assert_true(events.any(func(e: InputEvent) -> bool: return e is InputEventJoypadMotion), action)
		assert_true(events.any(func(e: InputEvent) -> bool: return e is InputEventJoypadButton), action)
		assert_true(events.any(func(e: InputEvent) -> bool: return e is InputEventKey), action)


func test_hints_follow_the_device() -> void:
	var hint := HintLabel.new()
	hint.text = "{accept} Escolher\n{back} Voltar"
	add_child_autofree(hint)
	assert_eq(hint.text, "[Enter] Escolher\n[Esc] Voltar")
	_button(JOY_BUTTON_DPAD_DOWN)
	assert_eq(hint.text, "[A] Escolher\n[B] Voltar")
	Controls.device = Controls.Device.PLAYSTATION
	assert_eq(hint.text, "[X] Escolher\n[Bola] Voltar")
	_key(KEY_W)
	assert_eq(hint.text, "[Enter] Escolher\n[Esc] Voltar")


func test_the_maker_comes_from_the_name() -> void:
	assert_eq(Controls.device_for("PS5 Controller"), Controls.Device.PLAYSTATION)
	assert_eq(Controls.device_for("Sony DualSense"), Controls.Device.PLAYSTATION)
	assert_eq(Controls.device_for("Nintendo Switch Pro Controller"), Controls.Device.NINTENDO)
	assert_eq(Controls.device_for("Xbox Wireless Controller"), Controls.Device.XBOX)
	assert_eq(Controls.device_for("Generic USB Joystick"), Controls.Device.XBOX)


func test_no_dialogue_names_a_key() -> void:
	for file: String in DirAccess.get_files_at("res://data/dialogues"):
		var dialogue := load("res://data/dialogues/" + file.trim_suffix(".remap")) as DialogueData
		if dialogue == null:
			continue
		for line: DialogueLine in dialogue.lines:
			for word: String in ["[E]", "[Enter]", "WASD", "[Esc]"]:
				assert_false(word in line.text, file)
			assert_false("{" in Controls.text(line.text), file)
