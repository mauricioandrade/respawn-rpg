extends PixelCanvas
## Aviso de conquista ganha. Fica por cima de tudo, atravessa a troca de cena e mostra uma de cada vez.

const SOUND: AudioStream = preload("res://assets/sons/mundo/conquista.wav")
const SLIDE_SECONDS: float = 0.3
const STAY_SECONDS: float = 3.0
## Distância do canto direito: no esquerdo fica a vida do herói.
const MARGIN: float = 6.0
const PADDING: float = 10.0

var _waiting: Array[AchievementData] = []
var _is_showing: bool = false

@onready var _panel: Control = $Panel
@onready var _icon: TextureRect = $Panel/Icon
@onready var _name: Label = $Panel/Name


func _ready() -> void:
	super()
	process_mode = Node.PROCESS_MODE_ALWAYS
	hide()
	GameState.achievement_unlocked.connect(announce)


func announce(achievement: AchievementData) -> void:
	_waiting.append(achievement)
	if not _is_showing:
		_show_waiting()


func _show_waiting() -> void:
	_is_showing = true
	while not _waiting.is_empty():
		await _present(_waiting.pop_front())
	_is_showing = false


func _present(achievement: AchievementData) -> void:
	_icon.texture = achievement.icon
	_name.text = achievement.display_name
	var title: Label = $Panel/Title
	var text_width: float = maxf(_name.get_minimum_size().x, title.get_minimum_size().x)
	_panel.size.x = ceilf(_name.position.x + text_width + PADDING)
	_panel.position = Vector2(DESIGN_SIZE.x - _panel.size.x - MARGIN, -_panel.size.y)
	show()
	AudioBus.play(SOUND, 0.0, false)
	var tween: Tween = create_tween().set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_OUT)
	tween.tween_property(_panel, "position:y", MARGIN, SLIDE_SECONDS)
	tween.tween_interval(STAY_SECONDS)
	tween.tween_property(_panel, "position:y", -_panel.size.y, SLIDE_SECONDS)
	await tween.finished
	hide()
