class_name RowList
extends Control
## Lista vertical de escolhas, para teclado, controle e mouse.

signal pointed(index: int)
signal chosen(index: int)
signal cancelled
## Seta para os lados na linha apontada: step é -1 ou 1.
signal adjusted(index: int, step: int)

const ROW: int = 12
const GOLD_LIGHT := Color("ffe27a")
const MUTED := Color("b8bed8")
const DISABLED := Color("5a6592")

var _texts: Array[String] = []
var _enabled: Array[bool] = []
var _labels: Array[Label] = []
var _index: int = 0


## Monta tudo de novo, já com a linha index apontada.
func show_rows(texts: Array[String], enabled: Array[bool], index: int = 0) -> void:
	_texts = texts
	_enabled = enabled
	for label: Label in _labels:
		label.queue_free()
	_labels.clear()
	for i: int in texts.size():
		var label := Label.new()
		label.position = Vector2(0, i * ROW)
		label.size = Vector2(size.x, ROW)
		label.mouse_filter = MOUSE_FILTER_STOP
		label.gui_input.connect(_on_row_input.bind(i))
		add_child(label)
		_labels.append(label)
	_point_to(index)


func point_to(index: int) -> void:
	_move_to(index)


func pointed_index() -> int:
	return _index


func _unhandled_input(event: InputEvent) -> void:
	if not is_visible_in_tree() or event.is_echo():
		return
	if event.is_action_pressed("move_up"):
		_move_to(posmod(_index - 1, _texts.size()))
	elif event.is_action_pressed("move_down"):
		_move_to(posmod(_index + 1, _texts.size()))
	elif event.is_action_pressed("interact") or event.is_action_pressed("ui_accept"):
		_choose()
	elif event.is_action_pressed("move_left"):
		adjusted.emit(_index, -1)
	elif event.is_action_pressed("move_right"):
		adjusted.emit(_index, 1)
	# Lista sem saída, como a do título, deixa o Esc para a tela de opções.
	elif event.is_action_pressed("ui_cancel") and cancelled.has_connections():
		MenuSounds.back()
		cancelled.emit()
	else:
		return
	get_viewport().set_input_as_handled()


# Escolha do jogador; ao montar a lista, a primeira linha é apontada em silêncio.
func _move_to(index: int) -> void:
	if index != _index:
		MenuSounds.move()
	_point_to(index)


func _point_to(index: int) -> void:
	_index = index
	for i: int in _labels.size():
		_labels[i].text = ("> " if i == index else "  ") + _texts[i]
		var color: Color = GOLD_LIGHT if i == index else MUTED
		_labels[i].add_theme_color_override("font_color", color if _enabled[i] else DISABLED)
	pointed.emit(index)


func _choose() -> void:
	if not _enabled[_index]:
		MenuSounds.denied()
		return
	MenuSounds.confirm()
	chosen.emit(_index)


func _on_row_input(event: InputEvent, index: int) -> void:
	# Só o mouse que anda escolhe: parado em cima da lista, ele não muda a linha inicial.
	var motion := event as InputEventMouseMotion
	if motion != null and motion.relative != Vector2.ZERO and index != _index:
		_move_to(index)
	var button := event as InputEventMouseButton
	if button != null and button.pressed and button.button_index == MOUSE_BUTTON_LEFT:
		_point_to(index)
		_choose()
