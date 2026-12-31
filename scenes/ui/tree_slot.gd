class_name TreeSlot
extends Control
## Um nó da árvore: o ícone na moldura, o nome e o preço. Apagado, aceso ou à espera de um ponto.

enum State {
	HIDDEN, ## ainda não sabe a habilidade
	LOCKED, ## falta acender o de cima
	NEXT, ## é o próximo do ramo
	LIT,
}

const SIZE := Vector2(148, 26)
const BOX := Rect2(0, 0, 28, 26)
const TEXT_LEFT: float = 32.0
const INK := Color("0c0a16")
const FILL := Color("171a30")
const FILL_LIT := Color("2d3357")
const LINE := Color("404873")
const READY := Color("7a84b0")
const LIGHT := Color("f6f8ff")
const MUTED := Color("b8bed8")
const FAINT := Color("5a6592")
const MASTERY := Color("85501a")
const CORNER := Vector2(4, 4)
const FLASH_SECONDS: float = 0.5
const ICON_TINTS: Dictionary[State, Color] = {
	State.HIDDEN: Color(0.45, 0.45, 0.55),
	State.LOCKED: Color(0.4, 0.4, 0.5),
	State.NEXT: Color(0.85, 0.85, 0.9),
	State.LIT: Color.WHITE,
}

var is_chosen: bool = false:
	set(value):
		is_chosen = value
		_refresh()

var _node: TreeNodeData
var _color: Color
var _cost: int
var _is_first: bool
var _is_mastery: bool
var _state: State = State.LOCKED
var _name: Label
var _price: Label


func _init(branch: TreeBranchData, index: int, cost: int) -> void:
	_node = branch.nodes[index]
	_color = branch.color
	_cost = cost
	_is_first = index == 0
	_is_mastery = index == branch.nodes.size() - 1
	size = SIZE
	mouse_filter = Control.MOUSE_FILTER_STOP
	_name = _add_label(4.0)
	_price = _add_label(15.0)


func show_state(state: State) -> void:
	_state = state
	_name.text = SkillText.UNKNOWN if state == State.HIDDEN else _node.title()
	_price.text = "Aceso" if state == State.LIT else TreeUI.points_text(_cost)
	_refresh()


## O clarão de quando acende.
func flash() -> void:
	modulate = Color(2.5, 2.2, 1.8)
	create_tween().tween_property(self, "modulate", Color.WHITE, FLASH_SECONDS)


func _refresh() -> void:
	var is_bright: bool = _state in [State.NEXT, State.LIT]
	var name_color: Color = LIGHT if is_bright else FAINT
	_name.add_theme_color_override("font_color", ShopUI.GOLD_LIGHT if is_chosen else name_color)
	var price_color: Color = MUTED if is_bright else FAINT
	_price.add_theme_color_override("font_color", _color if _state == State.LIT else price_color)
	queue_redraw()


func _add_label(top: float) -> Label:
	var label := Label.new()
	label.position = Vector2(TEXT_LEFT, top)
	label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(label)
	return label


func _draw() -> void:
	var is_lit: bool = _state == State.LIT
	if not _is_first:
		draw_rect(Rect2(13, -6, 2, 6), _color if is_lit else LINE)
	if _is_mastery:
		draw_rect(BOX.grow(1.0), INK)
	var edge: Color = READY if _state == State.NEXT else LINE
	if is_lit:
		edge = ShopUI.GOLD_LIGHT if _is_mastery else _color
	draw_rect(BOX, edge)
	draw_rect(BOX.grow(-1.0), INK)
	draw_rect(BOX.grow(-2.0), FILL_LIT if is_lit else FILL)
	if _is_mastery:
		for corner: Vector2 in [Vector2.ZERO, Vector2(1, 0), Vector2(0, 1), Vector2.ONE]:
			draw_rect(Rect2(corner * (BOX.size - CORNER), CORNER), ShopUI.GOLD_LIGHT if is_lit or is_chosen else MASTERY)
	if _state == State.HIDDEN:
		var font: Font = get_theme_default_font()
		draw_string(font, Vector2(10, 17), "?", HORIZONTAL_ALIGNMENT_LEFT, -1, 8, FAINT)
	else:
		draw_texture(_node.icon, ((BOX.size - _node.icon.get_size()) / 2.0).floor(), ICON_TINTS[_state])
	if is_chosen:
		_draw_focus()


func _draw_focus() -> void:
	var around: Rect2 = BOX.grow(3.0)
	for corner: Vector2 in [Vector2.ZERO, Vector2(1, 0), Vector2(0, 1), Vector2.ONE]:
		draw_rect(Rect2(around.position + corner * (around.size - Vector2(6, 1)), Vector2(6, 1)), ShopUI.GOLD_LIGHT)
		draw_rect(Rect2(around.position + corner * (around.size - Vector2(1, 6)), Vector2(1, 6)), ShopUI.GOLD_LIGHT)
