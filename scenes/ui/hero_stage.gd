class_name HeroStage
extends Control
## Salão da seleção: parede, piso, colunas e um pedestal por herói.

const TILE: int = 32
const PILLARS_X: Array[int] = [14, 154, 294, 434]
## Quantos heróis cabem na tela. Com mais, a fila anda.
const VISIBLE: int = 3
const FIRST_X: int = 100
const SPACING: int = 140
const PEDESTAL_Y: float = 125.0
const STONE: Array[Color] = [
	Color("14162a"), Color("1f2340"), Color("2d3357"), Color("404873"), Color("5a6592"), Color("7f8bb5")
]

@export var tiles: Texture2D
@export var pillar: Texture2D

var _rings: Array[Color] = []
var _selected: int = 0
var _first: int = 0

@onready var _wall: Control = $Wall


func _ready() -> void:
	_wall.draw.connect(_draw_wall)


## Centro da coluna na tela, com a fila começando em first.
static func column_x(index: int, first: int = 0) -> int:
	return FIRST_X + (index - first) * SPACING


func show_selection(rings: Array[Color], selected: int, first: int) -> void:
	_rings = rings
	_selected = selected
	_first = first
	(_wall.material as ShaderMaterial).set_shader_parameter("selected_x", column_x(selected, first))
	queue_redraw()


# Fica em um nó próprio porque o shader de luz vale só para a parede.
func _draw_wall() -> void:
	for y: int in 9:
		for x: int in 15:
			# Em base.png, a segunda linha tem três pisos e depois três paredes.
			var column: int = (x * 5 + y * 3) % 3 + (3 if y < 3 else 0)
			var source := Rect2(column * TILE, TILE, TILE, TILE)
			_wall.draw_texture_rect_region(tiles, Rect2(x * TILE, y * TILE, TILE, TILE), source)


func _draw() -> void:
	for x: int in PILLARS_X:
		draw_texture(pillar, Vector2(x, 34))
	for i: int in range(_first, mini(_first + VISIBLE, _rings.size())):
		_draw_pedestal(column_x(i, _first), _rings[i] if i == _selected else _rings[i].darkened(0.45))


func _draw_pedestal(x: float, ring: Color) -> void:
	_ellipse(Vector2(x, PEDESTAL_Y + 10.0), Vector2(56, 10), STONE[0])
	_ellipse(Vector2(x, PEDESTAL_Y + 9.0), Vector2(55, 9), STONE[2])
	draw_rect(Rect2(x - 55, PEDESTAL_Y, 110, 9), STONE[2])
	_ellipse(Vector2(x, PEDESTAL_Y + 1.0), Vector2(55, 10), STONE[0])
	_ellipse(Vector2(x, PEDESTAL_Y), Vector2(54, 10), STONE[4])
	_ellipse(Vector2(x, PEDESTAL_Y + 1.0), Vector2(52, 9), STONE[3])
	_ellipse(Vector2(x, PEDESTAL_Y), Vector2(45, 7), ring)
	_ellipse(Vector2(x, PEDESTAL_Y), Vector2(44, 6), STONE[3])
	_ellipse(Vector2(x, PEDESTAL_Y), Vector2(30, 5), STONE[1])


# Elipse em linhas inteiras, sem suavizar a borda.
func _ellipse(center: Vector2, radius: Vector2, color: Color) -> void:
	for row: int in range(-int(radius.y), int(radius.y)):
		var level: float = (row + 0.5) / radius.y
		var half: float = roundf(radius.x * sqrt(1.0 - level * level))
		draw_rect(Rect2(center.x - half, center.y + row, half * 2.0, 1.0), color)
