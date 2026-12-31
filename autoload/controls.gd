extends Node
## Teclado ou controle: descobre qual o jogador usa, dá o nome certo aos botões e
## faz cada inclinada do analógico valer um passo só nos menus.

signal device_changed

enum Device { KEYBOARD, XBOX, PLAYSTATION, NINTENDO }

## Marcas aceitas nos textos do jogo, com o nome em cada aparelho.
const NAMES: Dictionary[Device, Dictionary] = {
	Device.KEYBOARD: {"walk": "WASD ou com as setas", "interact": "[E]", "accept": "[Enter]", "back": "[Esc]"},
	Device.XBOX: {"walk": "o analógico ou o direcional", "interact": "[A]", "accept": "[A]", "back": "[B]"},
	Device.PLAYSTATION: {"walk": "o analógico ou o direcional", "interact": "[X]", "accept": "[X]", "back": "[Bola]"},
	# O jogo segue a posição do botão, e na Nintendo o de baixo é o B.
	Device.NINTENDO: {"walk": "o analógico ou o direcional", "interact": "[B]", "accept": "[B]", "back": "[A]"},
}
const PLAYSTATION_WORDS: Array[String] = ["playstation", "dualsense", "dualshock", "sony", "ps3", "ps4", "ps5"]
const NINTENDO_WORDS: Array[String] = ["nintendo", "switch", "joy-con"]

## Quanto inclinar para valer um passo, e quanto soltar para poder dar outro.
const TILT: float = 0.6
const REST: float = 0.35
## Na diagonal, a direção só muda quando a outra fica bem mais forte.
const TURN: float = 1.5

var device: Device = Device.KEYBOARD:
	set(value):
		if value != device:
			device = value
			device_changed.emit()

var _stick: Vector2 = Vector2.ZERO
var _held: StringName = &""


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	Input.joy_connection_changed.connect(_on_joy_connection_changed)


## Troca as marcas, como {accept}, pelo nome do botão em uso.
func text(raw: String) -> String:
	return raw.format(NAMES[device])


static func device_for(joy_name: String) -> Device:
	var lower: String = joy_name.to_lower()
	for word: String in PLAYSTATION_WORDS:
		if word in lower:
			return Device.PLAYSTATION
	for word: String in NINTENDO_WORDS:
		if word in lower:
			return Device.NINTENDO
	return Device.XBOX


func _input(event: InputEvent) -> void:
	if event is InputEventKey or event is InputEventMouseButton:
		device = Device.KEYBOARD
	elif event is InputEventJoypadButton:
		device = device_for(Input.get_joy_name(event.device))
	elif event is InputEventJoypadMotion:
		_read_stick(event as InputEventJoypadMotion)


func _read_stick(motion: InputEventJoypadMotion) -> void:
	if motion.axis == JOY_AXIS_LEFT_X:
		_stick.x = motion.axis_value
	elif motion.axis == JOY_AXIS_LEFT_Y:
		_stick.y = motion.axis_value
	else:
		return
	if maxf(absf(_stick.x), absf(_stick.y)) >= TILT:
		device = device_for(Input.get_joy_name(motion.device))
	var direction: StringName = _direction()
	if direction != _held:
		_held = direction
		if direction != &"":
			var step := InputEventAction.new()
			step.action = direction
			step.pressed = true
			get_viewport().push_input(step)
	# O movimento cru dispararia os menus a cada tremida. Quem anda no mapa lê o Input direto.
	get_viewport().set_input_as_handled()


func _direction() -> StringName:
	var across: float = absf(_stick.x)
	var along: float = absf(_stick.y)
	if maxf(across, along) < REST:
		return &""
	if maxf(across, along) < TILT:
		return _held
	if _held != &"" and maxf(across, along) < minf(across, along) * TURN:
		return _held
	if across > along:
		return &"move_left" if _stick.x < 0.0 else &"move_right"
	return &"move_up" if _stick.y < 0.0 else &"move_down"


func _on_joy_connection_changed(_joy: int, is_connected_now: bool) -> void:
	if not is_connected_now:
		_stick = Vector2.ZERO
		_held = &""
		device = Device.KEYBOARD
