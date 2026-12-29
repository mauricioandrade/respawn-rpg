class_name EnemyPlate
extends Control
## Acima do inimigo: o golpe que ele vai usar e a barra de vida.

const WIDTH: float = 60.0
## Mais larga que a placa: os nomes compridos passam dela dos dois lados.
const TEXT_WIDTH: float = 200.0
const NORMAL := Color("f6f8ff")
const BACKDROP := Color(0.047, 0.039, 0.086, 0.72)
const HEAVY := Color("ff8d5a")
const BLOCKED := Color("8cf5d6")
const SPELL := Color("d9a6ff")
const LIFE := Color("e2503f")
const INK := Color("0c0a16")
const POINTER := Color("ffe27a")

var is_targeted: bool = false:
	set(value):
		is_targeted = value
		queue_redraw()

## Comprimento da barra. Ao lado dos inimigos enormes ela é bem maior.
var bar_width: float = WIDTH:
	set(value):
		if value != bar_width:
			bar_width = value
			queue_redraw()

var _ratio: float = 1.0
# Quanto falta para a magia falhar. Negativo: não está preparando nenhuma.
var _concentration: float = -1.0
var _label := Label.new()
var _marks := Label.new()


func _ready() -> void:
	size = Vector2(120, 22)
	mouse_filter = MOUSE_FILTER_IGNORE
	_label.size = Vector2(TEXT_WIDTH, 8)
	_label.position.x = (size.x - TEXT_WIDTH) / 2.0
	_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	add_child(_label)
	_marks.size = Vector2(TEXT_WIDTH, 8)
	_marks.position = Vector2((size.x - TEXT_WIDTH) / 2.0, -13)
	_marks.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	add_child(_marks)


## extra_hits: golpes a mais que vêm junto.
func show_intent(move: EnemyMoveData, extra_hits: int = 0, can_break: bool = false) -> void:
	var text: String = move.display_name + (" +%d" % extra_hits if extra_hits > 0 else "")
	_label.text = "! %s !" % text if move.is_heavy else text
	var color: Color = SPELL if move.is_spell() else NORMAL
	_label.add_theme_color_override("font_color", HEAVY if move.is_heavy and not move.is_spell() else color)
	_concentration = 1.0 if can_break else -1.0
	queue_redraw()


## O golpe anunciado não vai mais sair neste turno.
func block_intent() -> void:
	_label.text = "Sem ação"
	_concentration = -1.0
	_label.add_theme_color_override("font_color", BLOCKED)
	queue_redraw()


func clear_intent() -> void:
	_label.text = ""
	_concentration = -1.0
	queue_redraw()


## Marcas que o herói deixou nele, acima do golpe anunciado.
func set_marks(marks: MarkData, amount: int) -> void:
	_marks.text = marks.plate_format % amount if amount > 0 else ""
	_marks.add_theme_color_override("font_color", marks.color)
	queue_redraw()


func set_concentration(ratio: float) -> void:
	_concentration = ratio
	queue_redraw()


func set_life(ratio: float) -> void:
	_ratio = ratio
	queue_redraw()


## Largura do nome do golpe na tela. Zero: nenhum anunciado.
func text_width() -> float:
	return _width_of(_label) if _label.text != "" else 0.0


func _width_of(label: Label) -> float:
	return label.text.length() * 8.0 + 6.0


func _draw() -> void:
	if bar_width > WIDTH:
		# Um fundo só para o nome e a barra, para a placa não parecer solta no cenário.
		var back: float = maxf(bar_width, text_width())
		draw_rect(Rect2((size.x - back) / 2.0, -2.0, back, 13.0), BACKDROP)
	for label: Label in [_label, _marks]:
		if label.text != "" and (label == _marks or bar_width <= WIDTH):
			var width: float = _width_of(label)
			draw_rect(Rect2((size.x - width) / 2.0, label.position.y - 2.0, width, 11.0), BACKDROP)
	var box := Rect2((size.x - bar_width) / 2.0, 11.0, bar_width, 5.0)
	draw_rect(box, INK)
	var inside: Rect2 = box.grow(-1.0)
	inside.size.x = ceilf(inside.size.x * _ratio)
	draw_rect(inside, LIFE)
	if _concentration >= 0.0:
		var focus := Rect2(box.position + Vector2(0.0, 6.0), Vector2(bar_width, 4.0))
		draw_rect(focus, INK)
		focus = focus.grow(-1.0)
		focus.size.x = ceilf(focus.size.x * _concentration)
		draw_rect(focus, SPELL)
	if is_targeted:
		for i: int in 7:
			draw_rect(Rect2(size.x / 2.0 - 7.0 + i, 21.0 + i, 14.0 - i * 2.0, 1.0), INK)
		for i: int in 5:
			draw_rect(Rect2(size.x / 2.0 - 5.0 + i, 22.0 + i, 10.0 - i * 2.0, 1.0), POINTER)
