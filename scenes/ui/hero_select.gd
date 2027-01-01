class_name HeroSelect
extends PixelCanvas
## Escolha do herói, da campanha (continuar ou nova) e do modo de dificuldade.

enum Step { HERO, CAMPAIGN, ERASE, MODE }

const GOLD := Color("ebb83f")
const GOLD_LIGHT := Color("ffe27a")
const MUTED := Color("b8bed8")
const SHEET_FRAME := Rect2(0, 0, 80, 96)
const OPTION_HEIGHT: int = 12
const HINT_Y_ALONE: float = 212.0
## Espaço entre a última opção e a dica.
const HINT_GAP: float = 6.0

const CONTINUE: String = "Continuar"
const NEW_CAMPAIGN: String = "Nova campanha"
const KEEP: String = "Não"
const ERASE: String = "Sim"
## Sobre a cabeça de quem já chegou a um final.
const FINISHED: String = "Zerado"
const TITLE: String = "res://scenes/ui/title.tscn"

@export var heroes: Array[HeroData] = []
@export var modes: Array[ModeData] = []

## Trocável nos testes, para conferir a escolha sem mudar de cena.
var enter_world: Callable = _enter_world
var start_campaign: Callable = _start_campaign
var return_to_title: Callable = SceneRouter.go_to_scene.bind(TITLE)

var _step: Step = Step.HERO
var _hero_index: int = 0
var _option_index: int = 0
var _options: Array[String] = []
var _save: SaveResult
var _hero_names: Array[Label] = []
var _endings: EndingRecord = GameState.endings.read()
var _challenges: ChallengeRecord = GameState.challenges.read()
## Primeiro herói à vista. A fila anda quando a escolha sai da tela.
var _first: int = 0
var _is_leaving: bool = false

@onready var _stage: HeroStage = $Screen/Stage
@onready var _columns: Control = $Screen/Columns
@onready var _more_left: Label = $Screen/MoreLeft
@onready var _more_right: Label = $Screen/MoreRight
@onready var _portrait: TextureRect = $Screen/Portrait
@onready var _name: Label = $Screen/HeroName
@onready var _class: Label = $Screen/HeroClass
@onready var _life: StatBar = $Screen/LifeBar
@onready var _magic: StatBar = $Screen/MagicBar
@onready var _defense: StatBar = $Screen/DefenseBar
@onready var _description: Label = $Screen/Description
@onready var _side_title: Label = $Screen/SideTitle
@onready var _side_text: Label = $Screen/SideText
@onready var _option_list: Control = $Screen/Options
@onready var _hint: HintLabel = $Screen/Hint


func _ready() -> void:
	super()
	for i: int in heroes.size():
		_add_column(i)
	_more_left.gui_input.connect(_on_more_input.bind(-1))
	_more_right.gui_input.connect(_on_more_input.bind(1))
	_go_to(Step.HERO)


func _unhandled_input(event: InputEvent) -> void:
	if _is_leaving:
		return
	if event.is_action_pressed("ui_accept"):
		_confirm()
	elif event.is_action_pressed("ui_cancel"):
		get_viewport().set_input_as_handled()
		_back()
	elif _step == Step.HERO:
		if event.is_action_pressed("move_left"):
			MenuSounds.move()
			_select_hero(posmod(_hero_index - 1, heroes.size()))
		elif event.is_action_pressed("move_right"):
			MenuSounds.move()
			_select_hero(posmod(_hero_index + 1, heroes.size()))
	elif event.is_action_pressed("move_up"):
		_point_to(posmod(_option_index - 1, _options.size()))
	elif event.is_action_pressed("move_down"):
		_point_to(posmod(_option_index + 1, _options.size()))


func _add_column(index: int) -> void:
	var x: int = HeroStage.column_x(index)
	var column := Control.new()
	column.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_columns.add_child(column)
	var frame := AtlasTexture.new()
	frame.atlas = heroes[index].walk_sheet
	frame.region = SHEET_FRAME
	var picture := TextureRect.new()
	picture.texture = frame
	picture.position = Vector2(x - 40, 32)
	picture.mouse_filter = Control.MOUSE_FILTER_IGNORE
	column.add_child(picture)
	var label := Label.new()
	label.position = Vector2(x - 60, 146)
	label.size = Vector2(120, 8)
	label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	column.add_child(label)
	_hero_names.append(label)
	if _endings.has_finished(heroes[index].id):
		var badge := Label.new()
		badge.text = FINISHED
		badge.position = Vector2(x - 60, 26)
		badge.size = Vector2(120, 8)
		badge.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		badge.add_theme_color_override("font_color", GOLD)
		column.add_child(badge)
	if _challenges.has_finished(heroes[index].id):
		var mark := QueueMark.new()
		mark.position = Vector2(x + 30, 27)
		column.add_child(mark)
	var click_area := Control.new()
	click_area.position = Vector2(x - 60, 32)
	click_area.size = Vector2(120, 124)
	click_area.gui_input.connect(_on_hero_input.bind(index))
	column.add_child(click_area)


func _on_hero_input(event: InputEvent, index: int) -> void:
	if _is_leaving or not _is_click(event):
		return
	# Clicar em outro herói volta para a escolha; clicar no escolhido confirma.
	if _step == Step.HERO and index == _hero_index:
		_confirm()
	else:
		MenuSounds.move()
		_hero_index = index
		_go_to(Step.HERO)


func _on_more_input(event: InputEvent, step: int) -> void:
	if not _is_leaving and _is_click(event):
		MenuSounds.move()
		_hero_index = posmod(_hero_index + step, heroes.size())
		_go_to(Step.HERO)


func _on_option_input(event: InputEvent, index: int) -> void:
	if _is_leaving or not _is_click(event):
		return
	_select_option(index)
	_confirm()


func _is_click(event: InputEvent) -> bool:
	var button := event as InputEventMouseButton
	return button != null and button.pressed and button.button_index == MOUSE_BUTTON_LEFT


func _go_to(step: Step) -> void:
	_step = step
	_option_index = 0
	_side_text.text = ""
	_hint.raw = "{accept} Escolher\n{back} Início" if step == Step.HERO else "{back} Voltar"
	match step:
		Step.HERO:
			_options = []
			_side_title.text = "DIFICULDADE"
		Step.CAMPAIGN:
			_show_campaign_options()
		Step.ERASE:
			_side_title.text = "APAGAR O SAVE?"
			_options = [KEEP, ERASE]
		Step.MODE:
			_side_title.text = "MODO"
			_options = []
			for i: int in modes.size():
				_options.append(modes[i].display_name)
				if modes[i].is_default:
					_option_index = i
	_hint.position.y = (
		HINT_Y_ALONE if _options.is_empty()
		else _option_list.position.y + _options.size() * OPTION_HEIGHT + HINT_GAP
	)
	_build_options()
	_select_hero(_hero_index)


func _show_campaign_options() -> void:
	match _save.status:
		SaveResult.Status.OK:
			_side_title.text = "CAMPANHA"
			_options = [CONTINUE, NEW_CAMPAIGN]
		SaveResult.Status.NEWER_VERSION:
			_side_title.text = "SAVE DE OUTRA VERSÃO"
			_options = [NEW_CAMPAIGN]
		_:
			_side_title.text = "SAVE COM DEFEITO"
			_options = [NEW_CAMPAIGN]


func _build_options() -> void:
	for old: Node in _option_list.get_children():
		_option_list.remove_child(old)
		old.queue_free()
	for i: int in _options.size():
		var label := Label.new()
		label.position = Vector2(0, i * OPTION_HEIGHT)
		label.size = Vector2(_option_list.size.x, 8)
		label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		label.mouse_filter = Control.MOUSE_FILTER_STOP
		label.gui_input.connect(_on_option_input.bind(i))
		label.mouse_entered.connect(_point_to.bind(i))
		_option_list.add_child(label)


func _select_hero(index: int) -> void:
	_hero_index = index
	_show_column(index)
	var hero: HeroData = heroes[index]
	var rings: Array[Color] = []
	for i: int in heroes.size():
		var hero_name: String = heroes[i].display_name.to_upper()
		rings.append(heroes[i].accent)
		_hero_names[i].text = "> %s <" % hero_name if i == index else hero_name
		_hero_names[i].add_theme_color_override("font_color", GOLD_LIGHT if i == index else MUTED)
	_stage.show_selection(rings, index, _first)
	_portrait.texture = hero.portrait
	_name.text = hero.display_name.to_upper()
	_class.text = hero.class_label
	_class.position.x = _name.position.x + 8 * (_name.text.length() + 1)
	_class.add_theme_color_override("font_color", hero.accent_light)
	_life.show_value(hero.life_bars, hero.accent)
	_magic.show_value(hero.magic_bars, hero.accent)
	_defense.show_value(hero.defense_bars, hero.accent)
	if _step == Step.HERO:
		_side_text.text = hero.difficulty_label
	_select_option(_option_index)


func _show_column(index: int) -> void:
	_first = clampi(_first, index - HeroStage.VISIBLE + 1, index)
	_columns.position.x = -_first * HeroStage.SPACING
	for i: int in _columns.get_child_count():
		(_columns.get_child(i) as Control).visible = i >= _first and i < _first + HeroStage.VISIBLE
	_more_left.visible = _first > 0
	_more_right.visible = _first + HeroStage.VISIBLE < heroes.size()


func _point_to(index: int) -> void:
	if not _is_leaving and index != _option_index:
		MenuSounds.move()
	_select_option(index)


func _select_option(index: int) -> void:
	if _is_leaving:
		return
	_option_index = index
	for i: int in _options.size():
		var label: Label = _option_list.get_child(i)
		label.text = "> %s <" % _options[i] if i == index else _options[i]
		label.add_theme_color_override("font_color", GOLD_LIGHT if i == index else MUTED)
	_description.text = modes[index].description if _step == Step.MODE else heroes[_hero_index].tagline


func _confirm() -> void:
	MenuSounds.confirm()
	var hero: HeroData = heroes[_hero_index]
	match _step:
		Step.HERO:
			_save = _read_save(hero.id)
			_go_to(Step.MODE if _save.status == SaveResult.Status.MISSING else Step.CAMPAIGN)
		Step.CAMPAIGN:
			if _options[_option_index] == CONTINUE:
				_is_leaving = true
				enter_world.call(
					hero, _mode_by_id(_save.data.mode_id), _save.data.room_id, _save.data.spawn, _save.data.progress
				)
			else:
				_go_to(Step.ERASE)
		Step.ERASE:
			_go_to(Step.MODE if _options[_option_index] == ERASE else Step.CAMPAIGN)
		Step.MODE:
			# O save antigo só é trocado quando a campanha nova chega à primeira sala.
			_is_leaving = true
			start_campaign.call(hero, modes[_option_index])


func _back() -> void:
	MenuSounds.back()
	match _step:
		Step.HERO:
			_is_leaving = true
			return_to_title.call()
		Step.CAMPAIGN:
			_go_to(Step.HERO)
		Step.ERASE:
			_go_to(Step.CAMPAIGN)
		Step.MODE:
			_go_to(Step.HERO if _save.status == SaveResult.Status.MISSING else Step.CAMPAIGN)


func _read_save(hero_id: StringName) -> SaveResult:
	var result: SaveResult = GameState.read_save(hero_id)
	if result.status == SaveResult.Status.OK and _mode_by_id(result.data.mode_id) == null:
		return SaveResult.new(SaveResult.Status.CORRUPT)
	return result


func _mode_by_id(id: StringName) -> ModeData:
	for mode: ModeData in modes:
		if mode.id == id:
			return mode
	return null


func _enter_world(
	hero: HeroData, mode: ModeData, room_id: StringName, spawn: StringName, progress: ProgressSnapshot
) -> void:
	GameState.begin(hero, mode, progress)
	SceneRouter.go_to_room(GameState.room_path(room_id), spawn, Facing.Direction.DOWN)


func _start_campaign(hero: HeroData, mode: ModeData) -> void:
	GameState.begin(hero, mode)
	SceneRouter.go_to_scene(hero.prologue if hero.prologue != "" else GameState.GOD_HALL)
