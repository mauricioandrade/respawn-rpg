@tool
class_name StatBar
extends Control
## Dez quadradinhos, preenchidos até o valor.

const TOTAL: int = 10
const STEP: float = 9.0
const EMPTY := Color("1f2340")

var value: int = 0
var color: Color = Color.WHITE


func show_value(new_value: int, new_color: Color) -> void:
	value = new_value
	color = new_color
	queue_redraw()


func _draw() -> void:
	for i: int in TOTAL:
		draw_rect(Rect2(i * STEP, 0.0, 7.0, 7.0), color if i < value else EMPTY)
