class_name BattleUI
extends PixelCanvas
## Interface da batalha: mensagem, avisos dos inimigos, barras, menu e o fim da luta.

signal continued

const NUMBER_RISE: float = 18.0

var _camera: Camera3D
var _plates: Array[EnemyPlate] = []
var _is_waiting: bool = false

@onready var menu: BattleMenu = $Screen/Menu
@onready var status: BattleStatus = $Screen/Status
@onready var _screen: Control = $Screen
@onready var _message: Label = $Screen/MessageBox/Message
@onready var _message_box: Control = $Screen/MessageBox
@onready var _hero_name: Label = $Screen/HeroName
@onready var _description: Label = $Screen/Description
@onready var _ending: Control = $Screen/Ending
@onready var _ending_title: Label = $Screen/Ending/Title
@onready var _ending_text: Label = $Screen/Ending/Text
@onready var _ending_hint: Label = $Screen/Ending/Hint


func setup(hero_data: HeroData, battle: Battle, camera: Camera3D) -> void:
	_camera = camera
	_hero_name.text = hero_data.display_name
	status.setup(battle.hero, hero_data.accent)
	menu.setup(battle)
	menu.description_changed.connect(func(text: String) -> void: _description.text = text)
	menu.target_pointed.connect(_point_at)
	for enemy: BattleEnemy in battle.enemies:
		var plate := EnemyPlate.new()
		_screen.add_child(plate)
		_screen.move_child(plate, 0)
		_plates.append(plate)


func plate(index: int) -> EnemyPlate:
	return _plates[index]


func place_plate(index: int, head: Vector3) -> void:
	_plates[index].position = (_to_screen(head) - Vector2(60, 24)).round()


func say(text: String) -> void:
	_message.text = text
	_message_box.visible = text != ""


func pop_number(place: Vector3, text: String, color: Color) -> void:
	var label := Label.new()
	label.text = text
	label.size = Vector2(80, 8)
	label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	label.add_theme_color_override("font_color", color)
	label.position = (_to_screen(place) - Vector2(40, 0)).round()
	_screen.add_child(label)
	var tween: Tween = label.create_tween()
	tween.tween_property(label, "position:y", label.position.y - NUMBER_RISE, 0.5)
	tween.tween_interval(0.25)
	tween.tween_callback(label.queue_free)


## Mostra o fim da luta e espera o jogador confirmar.
func show_ending(title: String, text: String, hint: String = "[Enter] Continuar") -> void:
	say("")
	_ending_title.text = title
	_ending_text.text = text
	_ending_hint.text = hint
	_ending.show()
	_is_waiting = true
	await continued
	_ending.hide()


func _unhandled_input(event: InputEvent) -> void:
	if not _is_waiting:
		return
	if event.is_action_pressed("ui_accept") or event.is_action_pressed("interact"):
		_is_waiting = false
		get_viewport().set_input_as_handled()
		continued.emit()


func _point_at(index: int) -> void:
	for i: int in _plates.size():
		_plates[i].is_targeted = i == index


func _to_screen(place: Vector3) -> Vector2:
	return (_camera.unproject_position(place) - offset) / scale
