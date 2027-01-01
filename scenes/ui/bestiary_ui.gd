class_name BestiaryUI
extends PixelCanvas
## Livro de criaturas: os quadradinhos e a página de cada uma. O jogo fica pausado enquanto ele está aberto.

signal closed

const UNKNOWN: String = "???"
const UNKNOWN_TEXT: String = "Ainda não encontrada."
const MET_TEXT: String = "Enfrentada, mas ainda não vencida."
const LOCKED_TEXT: String = "Vença esta criatura para saber mais."
## O que quebra cada couraça. Chave: EnemyData.shell_breaker.
const SHELL_TEXTS: Dictionary[StringName, String] = {
	&"encharcado": "Couraça: quebra quando ele está encharcado.",
	&"fogo": "Couraça: quebra com fogo.",
}
const COVER_TEXT: String = "Escudo: os outros recebem só %d%% de cada golpe."
const FIRE_WEAK_TEXT: String = "Fogo no chão: sofre %d%% a mais."
const FIRE_HEAL_TEXT: String = "Fogo no chão: não sofre, e ainda se cura."
const FIRE_IMMUNE_TEXT: String = "Fogo no chão: não sofre nada."
const NO_REVIVAL_TEXT: String = "A peça que levanta o herói não funciona aqui."

const HELP: String = "< > Outra página  "
const SCROLL_HELP: String = "Cima e baixo: golpes  "
const BACK_HELP: String = "{back} Voltar"

var _record: BestiaryRecord
var _pages: Array[BestiaryPageData] = []
var _index: int = 0

@onready var _cover: Control = $Cover
@onready var _count: Label = $Cover/Count
@onready var _grid: IconGrid = $Cover/Grid
@onready var _cover_name: Label = $Cover/Name
@onready var _cover_text: Label = $Cover/Text
@onready var _page: Control = $Page
@onready var _portrait: CreaturePortrait = $Page/Portrait
@onready var _name: Label = $Page/Name
@onready var _place: Label = $Page/Place
@onready var _description: Label = $Page/Description
@onready var _moves: MoveList = $Page/Moves
@onready var _no_moves: Label = $Page/NoMoves
@onready var _material: Label = $Page/Material
@onready var _care: Label = $Page/Care
@onready var _comment: Label = $Page/Comment
@onready var _help: HintLabel = $Page/Help


func _ready() -> void:
	super()
	process_mode = Node.PROCESS_MODE_ALWAYS
	hide()
	_page.hide()
	_grid.pointed.connect(_describe)
	_grid.chosen.connect(_open_page)
	_grid.cancelled.connect(close)


## Com await, volta quando o jogador fecha o livro.
func open() -> void:
	if visible or get_tree().paused:
		return
	_record = GameState.open_bestiary()
	_pages = GameState.BESTIARY.pages
	_count.text = "%d de %d" % [GameState.BESTIARY.defeated_count(_record), _pages.size()]
	var icons: Array[Texture2D] = []
	var states: Array[IconGrid.State] = []
	for page: BestiaryPageData in _pages:
		icons.append(page.icon)
		states.append(_state_of(page))
	get_tree().paused = true
	_page.hide()
	_cover.show()
	show()
	_grid.show_icons(icons, states)
	await closed


func close() -> void:
	hide()
	get_tree().paused = false
	closed.emit()


func _unhandled_input(event: InputEvent) -> void:
	if not visible or not _page.visible or event.is_echo():
		return
	if event.is_action_pressed("move_left"):
		_turn(-1)
	elif event.is_action_pressed("move_right"):
		_turn(1)
	elif event.is_action_pressed("move_up"):
		_scroll(-1)
	elif event.is_action_pressed("move_down"):
		_scroll(1)
	elif event.is_action_pressed("ui_cancel"):
		MenuSounds.back()
		_page.hide()
		_cover.show()
		_grid.point_to(_index)
	else:
		return
	get_viewport().set_input_as_handled()


func _scroll(step: int) -> void:
	if _moves.scroll(step):
		MenuSounds.move()


func _state_of(page: BestiaryPageData) -> IconGrid.State:
	if _record.last_defeated(page.enemies()) != &"":
		return IconGrid.State.OPEN
	return IconGrid.State.SHADOW if _record.last_met(page.enemies()) != &"" else IconGrid.State.UNKNOWN


func _describe(index: int) -> void:
	var page: BestiaryPageData = _pages[index]
	var state: IconGrid.State = _state_of(page)
	_cover_name.text = UNKNOWN if state == IconGrid.State.UNKNOWN else page.display_name
	_cover_name.add_theme_color_override("font_color", RowList.GOLD_LIGHT if state == IconGrid.State.OPEN else RowList.MUTED)
	match state:
		IconGrid.State.OPEN:
			_cover_text.text = page.region
		IconGrid.State.SHADOW:
			_cover_text.text = MET_TEXT
		_:
			_cover_text.text = UNKNOWN_TEXT


# Passa para a próxima página conhecida, dando a volta no livro.
func _turn(step: int) -> void:
	var index: int = posmod(_index + step, _pages.size())
	while _state_of(_pages[index]) == IconGrid.State.UNKNOWN:
		index = posmod(index + step, _pages.size())
	if index != _index:
		MenuSounds.move()
		_show_page(index)


func _open_page(index: int) -> void:
	if _state_of(_pages[index]) == IconGrid.State.UNKNOWN:
		MenuSounds.denied()
		return
	MenuSounds.confirm()
	_cover.hide()
	_page.show()
	_show_page(index)


func _show_page(index: int) -> void:
	_index = index
	var page: BestiaryPageData = _pages[index]
	var is_open: bool = _state_of(page) == IconGrid.State.OPEN
	# O Rival e o Rei mudam conforme o herói: vale a última versão.
	var known: StringName = _record.last_defeated(page.enemies()) if is_open else _record.last_met(page.enemies())
	var enemy: EnemyData = GameState.enemy_by_id(known)
	_portrait.show_creature(enemy.battle_sheet, is_open)
	_name.text = page.display_name
	_place.text = "%s, nível %d" % [page.region, enemy.level] if is_open else ""
	_description.text = page.description if is_open else LOCKED_TEXT
	var moves: Array[EnemyMoveData] = enemy.all_moves()
	if not is_open:
		moves = moves.filter(func(move: EnemyMoveData) -> bool: return _record.has_seen_move(enemy.id, move.id))
	_moves.show_moves(_without_repeated_names(moves))
	_help.raw = HELP + (SCROLL_HELP if _moves.can_scroll() else "") + BACK_HELP
	_no_moves.visible = moves.is_empty()
	_material.text = _material_text(page) if is_open else ""
	_care.text = care_text(enemy) if is_open else ""
	_comment.text = "%s: “%s”" % [GameState.hero_name(page.commenter), page.comment] if is_open else ""


# O golpe a mais de um chefe pode ser outro com o nome de um que ele já tem.
func _without_repeated_names(moves: Array[EnemyMoveData]) -> Array[EnemyMoveData]:
	var names: Array[String] = []
	return moves.filter(func(move: EnemyMoveData) -> bool:
		if move.display_name in names:
			return false
		names.append(move.display_name)
		return true
	)


func _material_text(page: BestiaryPageData) -> String:
	for id: StringName in page.encounters:
		for material: MaterialData in GameState.CONFIG.forge.dropped_by(id):
			return "Deixa: %s" % material.display_name
	return ""


## Pontos fracos e cuidados, tirados da ficha. Vazio: não tem nada de especial.
static func care_text(enemy: EnemyData) -> String:
	if enemy.shell_breaker != &"":
		return SHELL_TEXTS[enemy.shell_breaker]
	if enemy.cover_multiplier < 1.0:
		return COVER_TEXT % roundi(enemy.cover_multiplier * 100.0)
	if enemy.fire_multiplier > 1.0:
		return FIRE_WEAK_TEXT % roundi((enemy.fire_multiplier - 1.0) * 100.0)
	if enemy.fire_heal_ratio > 0.0:
		return FIRE_HEAL_TEXT
	if enemy.fire_multiplier <= 0.0:
		return FIRE_IMMUNE_TEXT
	return NO_REVIVAL_TEXT if enemy.denies_revival else ""
