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
const CARD_EDGE := Color("f6f8ff")
## Lugar da última carta à vista, da mesma coluna da manga.
const LAST_CARD_X: float = 152.0
const CARD_STEP: float = 10.0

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
var _action_color: Color = ACTION_ON
var _labels: Array[Label] = []
var _aim: Label
var _doses: Label
var _hero: BattleHero
var _inks: Array[int] = []
var _dose_count: int = 0
var _cards: Array[CardData] = []
## A próxima e, com a arma certa, as que vêm depois dela.
var _coming: Array[CardData] = []
var _sleeve: CardData


func setup(hero: BattleHero, accent: Color) -> void:
	_hero = hero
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
	if hero.data.lab != null:
		_inks = hero.inks.duplicate()
		_add_label("TINTA", Vector2(0, 2 * ROW), Vector2(48, 8), HORIZONTAL_ALIGNMENT_LEFT)
		_doses = _add_label("", Vector2(84, 3 * ROW), Vector2(84, 8), HORIZONTAL_ALIGNMENT_RIGHT)
		change_doses(0)
	if hero.data.deck != null:
		_add_label("MÃO", Vector2(0, 2 * ROW), Vector2(48, 8), HORIZONTAL_ALIGNMENT_LEFT)
		_add_label("Manga", Vector2(84, 3 * ROW), Vector2(64, 8), HORIZONTAL_ALIGNMENT_RIGHT)
		_add_label("Vem", Vector2(84, 2 * ROW), Vector2(_coming_x() - 88.0, 8), HORIZONTAL_ALIGNMENT_RIGHT)
	_refresh()


## As ações ganham a cor do ramo da árvore em que ele é especialista. null: a de sempre.
func show_branch(branch: TreeBranchData) -> void:
	_action_color = branch.color if branch != null else ACTION_ON
	queue_redraw()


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


func set_ink(index: int, value: int) -> void:
	_inks[index] = value
	queue_redraw()


## Fórmulas que ele bebeu e ainda valem, contra o que o corpo aguenta.
func change_doses(difference: int) -> void:
	if _hero.data.lab == null:
		return
	_dose_count += difference
	var limit: int = _hero.dose_limit()
	_doses.text = "Doses %d/%d" % [_dose_count, limit]
	_doses.add_theme_color_override("font_color", AIM_COLORS[BattleHero.Aim.CROOKED if _dose_count >= limit else BattleHero.Aim.STRAIGHT])


func show_hand(hand: CardHand) -> void:
	_cards = hand.cards.duplicate()
	_coming = hand.upcoming(_visible_cards())
	_sleeve = hand.sleeve
	queue_redraw()


func _visible_cards() -> int:
	return 1 + _hero.weapon.extra_visible_cards


# A primeira das que vêm: quanto mais cartas, mais à esquerda.
func _coming_x() -> float:
	return LAST_CARD_X - (_visible_cards() - 1) * CARD_STEP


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
	if _hero != null and _hero.data.lab != null:
		_draw_inks()
	if _hero != null and _hero.data.deck != null:
		for i: int in _cards.size():
			_draw_card(Vector2(BAR_X + i * 11.0, 2 * ROW - 1.0), _cards[i])
		for i: int in _visible_cards():
			_draw_card(Vector2(_coming_x() + i * CARD_STEP, 2 * ROW - 1.0), _coming[i] if i < _coming.size() else null)
		_draw_card(Vector2(LAST_CARD_X, 3 * ROW - 1.0), _sleeve)
	for i: int in 2:
		draw_rect(Rect2(BAR_X + i * 10.0, 3 * ROW, 7.0, 7.0), _action_color if i < _actions else ACTION_OFF)


func _draw_inks() -> void:
	var lab: LabData = _hero.data.lab
	for i: int in _inks.size():
		for dose: int in lab.maximum:
			var place := Vector2(BAR_X + i * (lab.maximum * 7.0 + 5.0) + dose * 7.0, 2 * ROW)
			draw_rect(Rect2(place, Vector2(6, 7)), EMPTY)
			if dose < _inks[i]:
				draw_rect(Rect2(place + Vector2.ONE, Vector2(4, 5)), lab.ink_colors[i])


# Sem carta, fica só o lugar vazio.
func _draw_card(place: Vector2, card: CardData) -> void:
	draw_rect(Rect2(place, Vector2(8, 10)), CARD_EDGE if card != null else ACTION_OFF)
	draw_rect(Rect2(place + Vector2.ONE, Vector2(6, 8)), card.color if card != null else EMPTY)


func _add_label(text: String, place: Vector2, box: Vector2, alignment: HorizontalAlignment) -> Label:
	var label := Label.new()
	label.text = text
	label.position = place
	label.size = box
	label.horizontal_alignment = alignment
	add_child(label)
	return label
