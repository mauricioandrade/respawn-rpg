class_name AchievementsUI
extends PixelCanvas
## Tela de conquistas, por cima do título. O jogo fica pausado enquanto ela está aberta.

const SECRET_NAME: String = "???"
const SECRET_TEXT: String = "Conquista secreta. Descubra jogando."

var _facts: AchievementFacts

@onready var _count: Label = $Panel/Count
@onready var _grid: IconGrid = $Panel/Grid
@onready var _name: Label = $Panel/Name
@onready var _progress: Label = $Panel/Progress
@onready var _details: Label = $Panel/Details


func _ready() -> void:
	super()
	process_mode = Node.PROCESS_MODE_ALWAYS
	hide()
	_grid.pointed.connect(_describe)
	_grid.cancelled.connect(close)


func open() -> void:
	if visible or get_tree().paused:
		return
	# Finais vistos antes de existirem conquistas também valem.
	GameState.refresh_achievements()
	_facts = GameState.achievement_facts()
	var list: AchievementList = GameState.ACHIEVEMENTS
	var icons: Array[Texture2D] = []
	var states: Array[IconGrid.State] = []
	for item: AchievementData in list.items:
		icons.append(item.icon)
		if _facts.record.has(item.id):
			states.append(IconGrid.State.OPEN)
		else:
			states.append(IconGrid.State.UNKNOWN if item.is_secret else IconGrid.State.SHADOW)
	_count.text = "%d de %d" % [list.unlocked_count(_facts.record), list.items.size()]
	get_tree().paused = true
	show()
	_grid.show_icons(icons, states)


func close() -> void:
	hide()
	get_tree().paused = false


func _describe(index: int) -> void:
	var item: AchievementData = GameState.ACHIEVEMENTS.items[index]
	var is_unlocked: bool = _facts.record.has(item.id)
	var is_hidden: bool = item.is_secret and not is_unlocked
	_name.text = SECRET_NAME if is_hidden else item.display_name
	_name.add_theme_color_override("font_color", RowList.GOLD_LIGHT if is_unlocked else RowList.MUTED)
	_details.text = SECRET_TEXT if is_hidden else item.description
	var done: Vector2i = item.progress(_facts)
	_progress.text = "" if is_hidden or is_unlocked or done.y == 0 else "%d de %d" % [done.x, done.y]
