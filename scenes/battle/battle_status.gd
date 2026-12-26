class_name BattleStatus
extends Control
## Barras do herói: vida, magia, recurso próprio e ações que restam.

const BAR_X: float = 48.0
const BAR_WIDTH: float = 60.0
const ROW: float = 13.0
const LIFE := Color("e2503f")
const MAGIC := Color("3a8cec")
const EMPTY := Color("0c0a16")
const ACTION_ON := Color("ffe27a")
const ACTION_OFF := Color("404873")

const AIM_TEXTS: Dictionary[BattleHero.Aim, String] = {
	BattleHero.Aim.CROOKED: "Mira torta",
	BattleHero.Aim.STRAIGHT: "Mira certa",
	BattleHero.Aim.STRONG: "Mira forte",
}
const AIM_COLORS: Dictionary[BattleHero.Aim, Color] = {
	BattleHero.Aim.CROOKED: Color("ff8d5a"),
	BattleHero.Aim.STRAIGHT: Color("9be07f"),
	BattleHero.Aim.STRONG: Color("ffe27a"),
}

var _values: Array[Vector2] = []
var _colors: Array[Color] = [LIFE, MAGIC]
var _actions: int = 0
var _labels: Array[Label] = []
var _aim: Label


func setup(hero: BattleHero, accent: Color) -> void:
	_colors.append(accent)
	_values = [Vector2(hero.life, hero.max_life), Vector2(hero.magic, hero.data.magic)]
	var names: Array[String] = ["VIDA", "MAGIA"]
	if hero.data.gauge != null:
		_values.append(Vector2(hero.gauge, hero.data.gauge.maximum))
		var gauge: GaugeData = hero.data.gauge
		names.append(gauge.short_name if gauge.short_name != "" else gauge.display_name.left(5).to_upper())
	for i: int in names.size():
		_add_label(names[i], Vector2(0, i * ROW), Vector2(48, 8), HORIZONTAL_ALIGNMENT_LEFT)
		_labels.append(_add_label("", Vector2(112, i * ROW), Vector2(56, 8), HORIZONTAL_ALIGNMENT_RIGHT))
	_add_label("Ações", Vector2(0, 3 * ROW), Vector2(48, 8), HORIZONTAL_ALIGNMENT_LEFT)
	if hero.data.aim != null:
		_aim = _add_label("", Vector2(84, 3 * ROW), Vector2(84, 8), HORIZONTAL_ALIGNMENT_RIGHT)
	_refresh()


func change_life(difference: float) -> void:
	_set_value(0, clampf(_values[0].x + difference, 0.0, _values[0].y))


func set_magic(value: float) -> void:
	_set_value(1, value)


func set_gauge(value: float) -> void:
	_set_value(2, value)


## Como sai a próxima flecha, sempre à vista.
func set_aim(aim: BattleHero.Aim) -> void:
	_aim.text = AIM_TEXTS[aim]
	_aim.add_theme_color_override("font_color", AIM_COLORS[aim])


func set_actions(amount: int) -> void:
	_actions = amount
	queue_redraw()


func _set_value(index: int, value: float) -> void:
	_values[index].x = value
	_refresh()


func _refresh() -> void:
	for i: int in _labels.size():
		_labels[i].text = "%d/%d" % [ceili(_values[i].x), roundi(_values[i].y)]
	queue_redraw()


func _draw() -> void:
	for i: int in _values.size():
		var box := Rect2(BAR_X, i * ROW, BAR_WIDTH, 7.0)
		draw_rect(box, EMPTY)
		var inside: Rect2 = box.grow(-1.0)
		inside.size.x = roundf(inside.size.x * _values[i].x / _values[i].y)
		draw_rect(inside, _colors[i])
	for i: int in 2:
		draw_rect(Rect2(BAR_X + i * 10.0, 3 * ROW, 7.0, 7.0), ACTION_ON if i < _actions else ACTION_OFF)


func _add_label(text: String, place: Vector2, box: Vector2, alignment: HorizontalAlignment) -> Label:
	var label := Label.new()
	label.text = text
	label.position = place
	label.size = box
	label.horizontal_alignment = alignment
	add_child(label)
	return label
