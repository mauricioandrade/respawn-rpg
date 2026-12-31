class_name ForgeSide
extends Control
## Um lado da comparação: a vantagem em verde e o preço em laranja.

const GAIN := Color("78c56a")
const PRICE := Color("ff8d5a")
const LINE: float = 11.0
const TEXT_LEFT: float = 14.0
const TOP: float = 12.0

@export var title: String

var _gain: Label
var _price: Label
var _plus: Label
var _minus: Label


func _ready() -> void:
	_add(title, Vector2.ZERO).add_theme_color_override("font_color", ForgeCard.MUTED)
	_plus = _add("+", Vector2(0, TOP))
	_plus.add_theme_color_override("font_color", GAIN)
	_minus = _add("-", Vector2.ZERO)
	_minus.add_theme_color_override("font_color", PRICE)
	_gain = _add_text()
	_price = _add_text()


## null: a arma de sempre, descrita por plain.
func show_weapon(weapon: WeaponData, plain: String) -> void:
	_gain.text = weapon.gain if weapon != null else plain
	_price.text = weapon.price if weapon != null else ""
	_plus.visible = weapon != null
	_minus.visible = weapon != null
	_price.position.y = TOP + _gain.get_line_count() * LINE
	_minus.position.y = _price.position.y


## Onde o texto acaba.
func text_bottom() -> float:
	return _price.position.y + (_price.get_line_count() if _price.text != "" else 0) * LINE


func _add(text: String, place: Vector2) -> Label:
	var label := Label.new()
	label.text = text
	label.position = place
	add_child(label)
	return label


func _add_text() -> Label:
	var label: Label = _add("", Vector2(TEXT_LEFT, TOP))
	label.autowrap_mode = TextServer.AUTOWRAP_WORD
	label.add_theme_constant_override("line_spacing", int(LINE) - 8)
	label.size = Vector2(size.x - TEXT_LEFT, LINE)
	return label
