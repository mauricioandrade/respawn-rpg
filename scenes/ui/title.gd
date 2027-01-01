class_name TitleScreen
extends Node3D
## Tela de início: continua a campanha mais recente ou vai para a escolha do herói.

const MUSIC: AudioStream = preload("res://assets/musica/titulo.ogg")
const HERO_SELECT: String = "res://scenes/ui/hero_select.tscn"
const ENDING: String = "res://scenes/endings/ending.tscn"
## Quantas linhas cabem no painel do jeito que ele foi desenhado.
const MENU_ROWS: int = 4
const SWAY: float = 0.35
const SWAY_SPEED: float = 0.25
const LOGO_SECONDS: float = 1.1
const LOGO_RISE: float = 14.0

@export var heroes: Array[HeroData] = []
@export var modes: Array[ModeData] = []

## Trocáveis nos testes, para conferir a escolha sem sair da tela.
var continue_campaign: Callable = _continue_campaign
var choose_hero: Callable = SceneRouter.go_to_scene.bind(HERO_SELECT)
var quit: Callable = _quit
var open_options: Callable = Options.open
var open_achievements: Callable = _open_achievements
var open_bestiary: Callable = _open_bestiary
var show_true_ending: Callable = _show_true_ending

var _hero: HeroData
var _mode: ModeData
var _save: SaveData
var _actions: Array[Callable] = []
# Linhas que não saem do título.
var _overlays: Array[int] = []
var _is_leaving: bool = false
var _time: float = 0.0

@onready var _camera: Camera3D = $Camera3D
@onready var _logo: Control = $Screen/Logo
@onready var _menu: Control = $Screen/Menu
@onready var _list: RowList = $Screen/Menu/List
@onready var _achievements: AchievementsUI = $Achievements
@onready var _bestiary: BestiaryUI = $Bestiary


func _ready() -> void:
	AudioBus.play_music(MUSIC)
	_find_latest_campaign()
	# Antes que uma campanha nova apague um save anterior ao livro de criaturas.
	GameState.open_bestiary()
	var texts: Array[String] = []
	if _save != null:
		var level: String = ", nível %d" % _save.progress.level if _save.progress != null else ""
		texts.append("Continuar: %s%s" % [_hero.display_name, level])
		_actions.append(func() -> void: continue_campaign.call(_hero, _mode, _save))
	# Zerou com os nove: o final verdadeiro abre, e dá para rever quando quiser.
	if GameState.endings.read().has_all(GameState.CONFIG.heroes_to_finish):
		texts.append("Final verdadeiro")
		_actions.append(func() -> void: show_true_ending.call())
	texts.append_array(["Novo jogo", "Conquistas", "Criaturas", "Opções", "Sair"])
	_actions.append_array([
		func() -> void: choose_hero.call(),
		func() -> void: open_achievements.call(),
		func() -> void: open_bestiary.call(),
		func() -> void: open_options.call(),
		func() -> void: quit.call(),
	])
	# Conquistas, criaturas e opções abrem por cima: ninguém sai desta tela.
	_overlays = [texts.size() - 4, texts.size() - 3, texts.size() - 2]
	var enabled: Array[bool] = []
	enabled.resize(texts.size())
	enabled.fill(true)
	_menu.offset_top -= RowList.ROW * maxi(0, texts.size() - MENU_ROWS)
	_list.show_rows(texts, enabled)
	_widen_menu()
	_list.chosen.connect(_on_chosen)
	_reveal_logo()


func _process(delta: float) -> void:
	_time += delta
	_camera.position.x = sin(_time * SWAY_SPEED) * SWAY


# Save com defeito fica de fora daqui: quem avisa é a escolha do herói.
func _find_latest_campaign() -> void:
	var latest: int = 0
	for hero: HeroData in heroes:
		var result: SaveResult = GameState.read_save(hero.id)
		if result.status != SaveResult.Status.OK or GameState.saves.saved_at(hero.id) <= latest:
			continue
		var found: int = modes.find_custom(func(mode: ModeData) -> bool: return mode.id == result.data.mode_id)
		if found >= 0:
			latest = GameState.saves.saved_at(hero.id)
			_hero = hero
			_mode = modes[found]
			_save = result.data


func _reveal_logo() -> void:
	var rest: float = _logo.position.y
	_logo.position.y = rest - LOGO_RISE
	_logo.modulate.a = 0.0
	var tween: Tween = create_tween().set_parallel().set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_OUT)
	tween.tween_property(_logo, "position:y", rest, LOGO_SECONDS)
	tween.tween_property(_logo, "modulate:a", 1.0, LOGO_SECONDS)


func _on_chosen(index: int) -> void:
	if _is_leaving:
		return
	_is_leaving = index not in _overlays
	_actions[index].call()


func _continue_campaign(hero: HeroData, mode: ModeData, save: SaveData) -> void:
	GameState.begin(hero, mode, save.progress)
	SceneRouter.go_to_room(GameState.room_path(save.room_id), save.spawn, Facing.Direction.DOWN)


## Nome comprido na linha de continuar: o painel cresce para os dois lados.
func _widen_menu() -> void:
	var widest: float = 0.0
	for row: Label in _list.get_children():
		if not row.is_queued_for_deletion():
			widest = maxf(widest, row.get_minimum_size().x)
	var extra: float = maxf(0.0, ceilf((widest + _list.position.x * 2.0 - _menu.size.x) / 2.0))
	_menu.offset_left -= extra
	_menu.offset_right += extra


func _open_achievements() -> void:
	_achievements.open()


func _open_bestiary() -> void:
	_bestiary.open()


func _show_true_ending() -> void:
	GameState.choose_true_ending()
	SceneRouter.go_to_scene(ENDING)


func _quit() -> void:
	get_tree().quit()
