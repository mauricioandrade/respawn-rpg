@tool
class_name PixelPanel
extends Control
## Painel do jogo: moldura dourada, cantos em destaque e fundo azul pontilhado.

const INK := Color("0c0a16")
const GOLD_DARK := Color("85501a")
const GOLD_MIDDLE := Color("c08428")
const GOLD := Color("ebb83f")
const GOLD_LIGHT := Color("ffe27a")
const FILL: Array[Color] = [Color("14162a"), Color("1f2340"), Color("2d3357")]
const DITHER: Array[int] = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5]


func _draw() -> void:
	var box := Rect2(Vector2.ZERO, size)
	for color: Color in [INK, GOLD, GOLD_DARK, INK]:
		draw_rect(box, color)
		box = box.grow(-1.0)
	draw_rect(box, FILL[1])
	_draw_dither(Rect2i(box))
	for corner: Vector2 in [Vector2.ZERO, Vector2(1, 0), Vector2(0, 1), Vector2.ONE]:
		var place: Vector2 = corner * (size - Vector2(4, 4))
		draw_rect(Rect2(place, Vector2(4, 4)), GOLD_LIGHT)
		draw_rect(Rect2(place + Vector2.ONE, Vector2(3, 3)), GOLD_MIDDLE)


# Mais claro em cima, mais escuro embaixo.
func _draw_dither(box: Rect2i) -> void:
	for y: int in box.size.y:
		var level: float = lerpf(1.6, 0.3, float(y) / box.size.y)
		for x: int in box.size.x:
			var threshold: float = (DITHER[(y % 4) * 4 + x % 4] / 16.0 - 0.5) * 0.55
			var shade: int = clampi(roundi(level + threshold), 0, 2)
			if shade != 1:
				draw_rect(Rect2(box.position + Vector2i(x, y), Vector2.ONE), FILL[shade])
