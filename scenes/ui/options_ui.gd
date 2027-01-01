class_name OptionsUI
extends PixelCanvas
## Tela de opções, por cima de tudo. Abre no título, com Start ou com Esc, quando nada na tela usa o Esc.
## O jogo fica pausado enquanto ela está aberta.

enum Row { MUSIC, EFFECTS, AMBIENCE, FULLSCREEN, CAMERA, BATTLE_SPEED, TIMED_PRESS, CLOSE, LEAVE }

const DETAILS: Array[String] = [
	"Esquerda e direita mudam.",
	"Esquerda e direita mudam.",
	"Esquerda e direita mudam.",
	"F11 troca a qualquer hora.",
	"Zoom e tremor nas lutas.",
	"As falas não aceleram.",
	"O botão na hora do golpe.",
	"Volta para o jogo.",
	"Salva e volta para o título.",
]

## Trocável nos testes, para conferir a saída sem mudar de cena.
var leave: Callable = _leave

@onready var _list: RowList = $Panel/List
@onready var _details: Label = $Panel/Details


func _ready() -> void:
	super()
	process_mode = Node.PROCESS_MODE_ALWAYS
	hide()
	_list.pointed.connect(func(index: int) -> void: _details.text = DETAILS[index])
	_list.chosen.connect(_on_chosen)
	_list.adjusted.connect(_on_adjusted)
	_list.cancelled.connect(close)
	Settings.changed.connect(_refresh)


func open() -> void:
	# Pausado sem esta tela: uma troca de cena no meio.
	if visible or get_tree().paused:
		return
	get_tree().paused = true
	_list.show_rows(_texts(), _all_enabled())
	show()


func close() -> void:
	hide()
	get_tree().paused = false


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("menu") and not event.is_echo():
		if visible:
			close()
		else:
			open()
		get_viewport().set_input_as_handled()


func _texts() -> Array[String]:
	var data: SettingsData = Settings.data
	var texts: Array[String] = [
		"Música         < %d >" % data.music,
		"Efeitos        < %d >" % data.effects,
		"Ambiente       < %d >" % data.ambience,
		"Tela cheia     < %s >" % ("sim" if data.is_fullscreen else "não"),
		"Câmera viva    < %s >" % ("sim" if data.moves_camera else "não"),
		"Ritmo da luta  < %s >" % ("2x" if data.has_fast_battles else "1x"),
		"No Ponto       < %s >" % ("sim" if data.has_timed_press else "não"),
		"Voltar",
	]
	# No meio de uma luta ou da abertura não há onde salvar.
	if get_tree().current_scene is Room:
		texts.append("Sair para o início")
	return texts


func _all_enabled() -> Array[bool]:
	var enabled: Array[bool] = []
	enabled.resize(Row.size())
	enabled.fill(true)
	return enabled


func _refresh() -> void:
	if visible:
		_list.show_rows(_texts(), _all_enabled(), _list.pointed_index())


func _on_chosen(row: Row) -> void:
	match row:
		Row.CLOSE:
			close()
		Row.LEAVE:
			close()
			leave.call()
		Row.FULLSCREEN:
			Settings.toggle_fullscreen()
		Row.CAMERA:
			Settings.toggle_camera()
		Row.BATTLE_SPEED:
			Settings.toggle_battle_speed()
		Row.TIMED_PRESS:
			Settings.toggle_timed_press()
		_:
			# Enter e clique sobem o volume e, no máximo, recomeçam do mudo.
			_set_volume(row, posmod(_volume(row) + 1, SettingsData.MAX_VOLUME + 1))


func _on_adjusted(row: Row, step: int) -> void:
	if row == Row.FULLSCREEN:
		Settings.toggle_fullscreen()
	elif row == Row.CAMERA:
		Settings.toggle_camera()
	elif row == Row.BATTLE_SPEED:
		Settings.toggle_battle_speed()
	elif row == Row.TIMED_PRESS:
		Settings.toggle_timed_press()
	elif row in [Row.MUSIC, Row.EFFECTS, Row.AMBIENCE]:
		_set_volume(row, _volume(row) + step)
	else:
		return
	# Depois de mudar, para ouvir já no volume novo.
	MenuSounds.move()


func _volume(row: Row) -> int:
	match row:
		Row.MUSIC:
			return Settings.data.music
		Row.EFFECTS:
			return Settings.data.effects
		_:
			return Settings.data.ambience


func _set_volume(row: Row, volume: int) -> void:
	match row:
		Row.MUSIC:
			Settings.change_music(volume)
		Row.EFFECTS:
			Settings.change_effects(volume)
		_:
			Settings.change_ambience(volume)


func _leave() -> void:
	GameState.save()
	SceneRouter.go_to_scene(HeroSelect.TITLE)
