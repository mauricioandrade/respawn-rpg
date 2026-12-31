class_name ForgeCard
extends Control
## Um caminho da forja: a arma, o tipo e o preço, ou o nível dela.

const SIZE := Vector2(111, 70)
const INK := Color("0c0a16")
const BORDER := Color("404873")
const FILL := Color("171a30")
const FILL_CHOSEN := Color("1f2340")
const LIGHT := Color("f6f8ff")
const MUTED := Color("b8bed8")
const ICON_CENTER := Vector2(55, 24)
const FLASH_SECONDS: float = 0.5

var is_chosen: bool = false:
	set(value):
		is_chosen = value
		_note.add_theme_color_override("font_color", LIGHT if value else MUTED)
		queue_redraw()

var _path: WeaponPathData
var _note: Label


func _init(path: WeaponPathData) -> void:
	_path = path
	size = SIZE
	mouse_filter = Control.MOUSE_FILTER_STOP
	_add_label(path.style.display_name, 45).add_theme_color_override("font_color", path.style.color)
	_note = _add_label("", 57)


func show_note(text: String) -> void:
	_note.text = text


## O clarão da martelada.
func flash() -> void:
	modulate = Color(2.5, 2.2, 1.8)
	create_tween().tween_property(self, "modulate", Color.WHITE, FLASH_SECONDS)


func _add_label(text: String, top: float) -> Label:
	var label := Label.new()
	label.text = text
	label.position = Vector2(0, top)
	label.size = Vector2(SIZE.x, 8)
	label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	label.mouse_filter = Control.MOUSE_FILTER_IGNORE
	add_child(label)
	return label


func _draw() -> void:
	var box := Rect2(Vector2.ZERO, SIZE)
	draw_rect(box, INK)
	draw_rect(box.grow(-1.0), _path.style.color if is_chosen else BORDER)
	draw_rect(box.grow(-3.0 if is_chosen else -2.0), FILL_CHOSEN if is_chosen else FILL)
	var icon: Texture2D = _path.icon if _path.icon != null else _path.style.emblem
	draw_texture(icon, (ICON_CENTER - icon.get_size() / 2.0).floor())
