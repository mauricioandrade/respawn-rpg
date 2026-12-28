class_name AchievementGrid
extends Control
## Quadro com os desenhos das conquistas, para teclado, controle e mouse.

signal pointed(index: int)
signal cancelled

const COLUMNS: int = 10
const CELL: int = 38
const BOX: int = 32
const ICON: int = 24
const CLOSED := Color("0c0a16")
const OPEN := Color("2d3357")
const EDGE := Color("5a6592")
## Quem ainda não foi ganha aparece só como sombra.
const SHADOW := Color(0.24, 0.27, 0.42)

var _items: Array[AchievementData] = []
var _unlocked: Array[bool] = []
var _index: int = 0


func show_items(items: Array[AchievementData], unlocked: Array[bool]) -> void:
	_items = items
	_unlocked = unlocked
	_point_to(0)


func _draw() -> void:
	for i: int in _items.size():
		var box := Rect2(_place(i), Vector2(BOX, BOX))
		draw_rect(box, RowList.GOLD_LIGHT if i == _index else EDGE)
		draw_rect(box.grow(-2.0 if i == _index else -1.0), OPEN if _unlocked[i] else CLOSED)
		if _items[i].is_secret and not _unlocked[i]:
			var font: Font = get_theme_default_font()
			draw_string(font, box.position + Vector2(8, 25), "?", HORIZONTAL_ALIGNMENT_LEFT, -1, 16, EDGE)
			continue
		var icon := Rect2(box.position + Vector2.ONE * (BOX - ICON) / 2.0, Vector2(ICON, ICON))
		draw_texture_rect(_items[i].icon, icon, false, Color.WHITE if _unlocked[i] else SHADOW)


func _unhandled_input(event: InputEvent) -> void:
	if not is_visible_in_tree() or event.is_echo() or _items.is_empty():
		return
	if event.is_action_pressed("move_left"):
		_move_to(posmod(_index - 1, _items.size()))
	elif event.is_action_pressed("move_right"):
		_move_to(posmod(_index + 1, _items.size()))
	elif event.is_action_pressed("move_up"):
		_move_to(_step_row(-1))
	elif event.is_action_pressed("move_down"):
		_move_to(_step_row(1))
	elif event.is_action_pressed("ui_cancel"):
		MenuSounds.back()
		cancelled.emit()
	else:
		return
	get_viewport().set_input_as_handled()


func _gui_input(event: InputEvent) -> void:
	var motion := event as InputEventMouseMotion
	if motion == null or motion.relative == Vector2.ZERO:
		return
	for i: int in _items.size():
		if Rect2(_place(i), Vector2(BOX, BOX)).has_point(motion.position):
			_move_to(i)


func _place(index: int) -> Vector2:
	return Vector2(index % COLUMNS, floori(float(index) / COLUMNS)) * CELL


# Na última fileira incompleta, uma coluna sem desenho deixa o cursor onde está.
func _step_row(step: int) -> int:
	var rows: int = ceili(float(_items.size()) / COLUMNS)
	var row: int = posmod(floori(float(_index) / COLUMNS) + step, rows)
	var target: int = row * COLUMNS + _index % COLUMNS
	return target if target < _items.size() else _index


func _move_to(index: int) -> void:
	if index != _index:
		MenuSounds.move()
		_point_to(index)


func _point_to(index: int) -> void:
	_index = index
	queue_redraw()
	pointed.emit(index)
