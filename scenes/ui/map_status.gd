class_name MapStatus
extends PixelCanvas
## Nível, vida, magia, experiência e moedas do herói, no canto do mapa.

const BAR_X: float = 10.0
const BAR_WIDTH: float = 124.0
const LIFE := Color("e2503f")
const MAGIC := Color("3a8cec")
const EXPERIENCE := Color("ebb83f")
const PANEL_HEIGHT: float = 58.0
const MEAL_HEIGHT: float = 11.0
const EMPTY := Color("0c0a16")

@onready var _panel: Control = $Panel
@onready var _name: Label = $Panel/HeroName
@onready var _level: Label = $Panel/Level
@onready var _coins: Label = $Panel/Coins
@onready var _meal: Label = $Panel/Meal
@onready var _bars: Control = $Panel/Bars


func _ready() -> void:
	super()
	_bars.draw.connect(_draw_bars)
	refresh()


func refresh() -> void:
	_name.text = GameState.hero_or_default().display_name
	_level.text = "Nv %d" % GameState.progress.level
	_coins.text = "%d moedas" % GameState.progress.coins
	var meal: MealData = GameState.progress.meal
	_meal.visible = meal != null
	if meal != null:
		_meal.text = "%s: %d" % [meal.display_name, GameState.progress.meal_fights]
	_panel.size.y = PANEL_HEIGHT + (MEAL_HEIGHT if meal != null else 0.0)
	_bars.queue_redraw()


func _draw_bars() -> void:
	var progress: HeroProgress = GameState.progress
	var needed: int = progress.experience_to_next()
	_draw_bar(0.0, 6.0, progress.life / progress.stats.life, LIFE)
	_draw_bar(8.0, 6.0, float(progress.magic) / progress.stats.magic, MAGIC)
	_draw_bar(16.0, 4.0, float(progress.experience) / needed if needed > 0 else 1.0, EXPERIENCE)


func _draw_bar(y: float, height: float, ratio: float, color: Color) -> void:
	_bars.draw_rect(Rect2(BAR_X, y, BAR_WIDTH, height), EMPTY)
	_bars.draw_rect(Rect2(BAR_X + 1.0, y + 1.0, roundf((BAR_WIDTH - 2.0) * ratio), height - 2.0), color)
