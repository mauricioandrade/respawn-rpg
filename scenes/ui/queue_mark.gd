class_name QueueMark
extends Control
## Coroa dourada de quem terminou a Fila dos Vencidos.

const WIDTH: int = 9
const SHAPE: Array[String] = [
	"#...#...#",
	"##.###.##",
	"#########",
	".#######.",
	".#######.",
]


func _init() -> void:
	size = Vector2(WIDTH, SHAPE.size())
	mouse_filter = MOUSE_FILTER_IGNORE


func _draw() -> void:
	for y: int in SHAPE.size():
		for x: int in WIDTH:
			if SHAPE[y][x] == "#":
				draw_rect(Rect2(x, y, 1, 1), RowList.GOLD_LIGHT)
