class_name IconGrid
extends Control
## Quadradinhos com desenhos, para teclado, controle e mouse. Serve às conquistas e ao livro de criaturas.

signal pointed(index: int)
signal chosen(index: int)
signal cancelled

enum State { UNKNOWN, SHADOW, OPEN }

const COLUMNS: int = 10
const CELL: int = 38
const BOX: int = 32
const CLOSED := Color("0c0a16")
const LIT := Color("2d3357")
const EDGE := Color("5a6592")
const DIMMED := Color(0.24, 0.27, 0.42)

@export var icon_size: int = 24

var _icons: Array[Texture2D] = []
var _states: Array[State] = []
var _index: int = 0


## Um estado por desenho: o desconhecido vira um "?", e o de sombra aparece escuro.
func show_icons(icons: Array[Texture2D], states: Array[State], index: int = 0) -> void:
	_icons = icons
	_states = states
	_point_to(index)


func point_to(index: int) -> void:
	_point_to(index)


func _draw() -> void:
	for i: int in _icons.size():
		var box := Rect2(_place(i), Vector2(BOX, BOX))
		draw_rect(box, RowList.GOLD_LIGHT if i == _index else EDGE)
		draw_rect(box.grow(-2.0 if i == _index else -1.0), LIT if _states[i] == State.OPEN else CLOSED)
		if _states[i] == State.UNKNOWN:
			var font: Font = get_theme_default_font()
			draw_string(font, box.position + Vector2(8, 25), "?", HORIZONTAL_ALIGNMENT_LEFT, -1, 16, EDGE)
			continue
		var icon := Rect2(box.position + Vector2.ONE * (BOX - icon_size) / 2.0, Vector2(icon_size, icon_size))
		draw_texture_rect(_icons[i], icon, false, Color.WHITE if _states[i] == State.OPEN else DIMMED)


func _unhandled_input(event: InputEvent) -> void:
	if not is_visible_in_tree() or event.is_echo() or _icons.is_empty():
		return
	if event.is_action_pressed("move_left"):
		_move_to(posmod(_index - 1, _icons.size()))
	elif event.is_action_pressed("move_right"):
		_move_to(posmod(_index + 1, _icons.size()))
	elif event.is_action_pressed("move_up"):
		_move_to(_step_row(-1))
	elif event.is_action_pressed("move_down"):
		_move_to(_step_row(1))
	elif event.is_action_pressed("interact") or event.is_action_pressed("ui_accept"):
		# Sem ninguém ouvindo, como nas conquistas, confirmar não faz nada.
		if not chosen.has_connections():
			return
		chosen.emit(_index)
	elif event.is_action_pressed("ui_cancel"):
		MenuSounds.back()
		cancelled.emit()
	else:
		return
	get_viewport().set_input_as_handled()


func _gui_input(event: InputEvent) -> void:
	var button := event as InputEventMouseButton
	if button != null and button.pressed and button.button_index == MOUSE_BUTTON_LEFT:
		var clicked: int = _icon_at(button.position)
		if clicked >= 0:
			_point_to(clicked)
			chosen.emit(clicked)
		return
	var motion := event as InputEventMouseMotion
	if motion == null or motion.relative == Vector2.ZERO:
		return
	var index: int = _icon_at(motion.position)
	if index >= 0:
		_move_to(index)


# -1: entre um quadradinho e outro.
func _icon_at(place: Vector2) -> int:
	for i: int in _icons.size():
		if Rect2(_place(i), Vector2(BOX, BOX)).has_point(place):
			return i
	return -1


func _place(index: int) -> Vector2:
	return Vector2(index % COLUMNS, floori(float(index) / COLUMNS)) * CELL


# Na última fileira incompleta, uma coluna sem desenho deixa o cursor onde está.
func _step_row(step: int) -> int:
	var rows: int = ceili(float(_icons.size()) / COLUMNS)
	var row: int = posmod(floori(float(_index) / COLUMNS) + step, rows)
	var target: int = row * COLUMNS + _index % COLUMNS
	return target if target < _icons.size() else _index


func _move_to(index: int) -> void:
	if index != _index:
		MenuSounds.move()
		_point_to(index)


func _point_to(index: int) -> void:
	_index = index
	queue_redraw()
	pointed.emit(index)
