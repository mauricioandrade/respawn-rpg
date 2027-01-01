class_name EnemyPlate
extends Control
## Acima do inimigo: o nome dele, a barra de vida e o golpe que vem.

const WIDTH: float = 60.0
## Mais larga que a placa: os nomes compridos passam dela dos dois lados.
const TEXT_WIDTH: float = 260.0
const BAR_TOP: float = 10.0
## Altura do golpe anunciado, e quanto ele desce para dar lugar à barra de concentração.
const INTENT_TOP: float = 18.0
const FOCUS_STEP: float = 4.0
const MARKS_RISE: float = 13.0
## Um símbolo de 9x9 para cada EnemyMoveData.Kind, antes do nome do golpe.
const SYMBOLS: Texture2D = preload("res://assets/habilidades/golpes.png")
const SYMBOL: float = 9.0
const SYMBOL_ROOM: float = 11.0
const NO_SYMBOL: int = -1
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
var _symbol: int = NO_SYMBOL
var _name := Label.new()
var _label := Label.new()
var _marks := Label.new()


func _ready() -> void:
	size = Vector2(120, 28)
	mouse_filter = MOUSE_FILTER_IGNORE
	_place_line(_name, 0.0)
	_place_line(_label, INTENT_TOP)
	_place_line(_marks, -MARKS_RISE)
	_name.add_theme_color_override("font_color", POINTER)


func _place_line(label: Label, top: float) -> void:
	label.size = Vector2(TEXT_WIDTH, 8)
	label.position = Vector2((size.x - TEXT_WIDTH) / 2.0, top)
	label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	add_child(label)


func show_name(text: String) -> void:
	_name.text = text
	queue_redraw()


## extra_hits: golpes a mais que vêm junto.
func show_intent(move: EnemyMoveData, extra_hits: int = 0, can_break: bool = false) -> void:
	var text: String = move.display_name + (" +%d" % extra_hits if extra_hits > 0 else "")
	_label.text = "! %s !" % text if move.is_heavy else text
	var color: Color = SPELL if move.is_spell() else NORMAL
	_label.add_theme_color_override("font_color", HEAVY if move.is_heavy and not move.is_spell() else color)
	_show_symbol(move.kind())
	set_concentration(1.0 if can_break else -1.0)


## O golpe anunciado não vai mais sair neste turno.
func block_intent() -> void:
	_label.text = "Sem ação"
	_show_symbol(NO_SYMBOL)
	set_concentration(-1.0)
	_label.add_theme_color_override("font_color", BLOCKED)


func clear_intent() -> void:
	_label.text = ""
	_show_symbol(NO_SYMBOL)
	set_concentration(-1.0)


# O texto anda para a direita, e o conjunto continua no meio.
func _show_symbol(symbol: int) -> void:
	_symbol = symbol
	_label.position.x = (size.x - TEXT_WIDTH + _symbol_room()) / 2.0


func _symbol_room() -> float:
	return SYMBOL_ROOM if _symbol != NO_SYMBOL else 0.0


## Marcas que o herói deixou nele, acima do nome.
func set_marks(marks: MarkData, amount: int) -> void:
	_marks.text = marks.plate_format % amount if amount > 0 else ""
	_marks.add_theme_color_override("font_color", marks.color)
	queue_redraw()


func set_concentration(ratio: float) -> void:
	_concentration = ratio
	_label.position.y = INTENT_TOP + (FOCUS_STEP if ratio >= 0.0 else 0.0)
	queue_redraw()


func set_life(ratio: float) -> void:
	_ratio = ratio
	queue_redraw()


## Largura do texto mais comprido da placa: o nome dele ou o golpe.
func text_width() -> float:
	return maxf(_width_of(_name), _width_of(_label) + _symbol_room() if _label.text != "" else 0.0)


## Quanto a placa ocupa acima do nome.
func marks_height() -> float:
	return MARKS_RISE if _marks.text != "" else 0.0


func _width_of(label: Label) -> float:
	return label.text.length() * 8.0 + 6.0


## Um bloco só: nome, barra encostada nele e, embaixo, a concentração e o golpe que vem.
func _draw() -> void:
	var bar: float = maxf(bar_width, _width_of(_name))
	var bottom: float = _label.position.y + 9.0 if _label.text != "" else BAR_TOP + 6.0
	var panel: float = maxf(bar, text_width()) + 2.0
	draw_rect(Rect2((size.x - panel) / 2.0, -2.0, panel, bottom + 2.0), BACKDROP)
	if _marks.text != "":
		var width: float = _width_of(_marks)
		draw_rect(Rect2((size.x - width) / 2.0, _marks.position.y - 2.0, width, 11.0), BACKDROP)
	var box := Rect2((size.x - bar) / 2.0, BAR_TOP, bar, 5.0)
	draw_rect(box, INK)
	var inside: Rect2 = box.grow(-1.0)
	inside.size.x = ceilf(inside.size.x * _ratio)
	draw_rect(inside, LIFE)
	if _concentration >= 0.0:
		var focus := Rect2(box.position + Vector2(0.0, 5.0), Vector2(bar, 4.0))
		draw_rect(focus, INK)
		focus = focus.grow(-1.0)
		focus.size.x = ceilf(focus.size.x * _concentration)
		draw_rect(focus, SPELL)
	if _symbol != NO_SYMBOL:
		var left: float = floorf((size.x - _width_of(_label) - _symbol_room()) / 2.0) + 3.0
		var piece := Rect2(_symbol * SYMBOL, 0.0, SYMBOL, SYMBOL)
		draw_texture_rect_region(SYMBOLS, Rect2(left, _label.position.y - 1.0, SYMBOL, SYMBOL), piece)
	if is_targeted:
		for i: int in 7:
			draw_rect(Rect2(size.x / 2.0 - 7.0 + i, bottom + 1.0 + i, 14.0 - i * 2.0, 1.0), INK)
		for i: int in 5:
			draw_rect(Rect2(size.x / 2.0 - 5.0 + i, bottom + 2.0 + i, 10.0 - i * 2.0, 1.0), POINTER)
