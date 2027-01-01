class_name SpeechBalloon
extends PixelPanel
## Frase curta em cima da cabeça do herói. Some sozinha e não para a luta.

const POP_SOUND: AudioStream = preload("res://assets/sons/batalha/balao.wav")
const MARGIN := Vector2(8, 7)
const TEXT_WIDTH: float = 150.0
const LINE: float = 12.0
const LETTER: float = 8.0
## Distância da borda da tela.
const EDGE: float = 6.0
const SCREEN_WIDTH: float = 480.0
const TOP: float = 28.0
const BASE_SECONDS: float = 1.1
const SECONDS_PER_LETTER: float = 0.04

## Velocidade da luta. A frase fica o mesmo tempo na tela em qualquer uma.
var pace: float = 1.0

var _label := Label.new()
var _left: float = 0.0


func _ready() -> void:
	mouse_filter = MOUSE_FILTER_IGNORE
	_label.position = MARGIN
	_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_label.add_theme_constant_override("line_spacing", int(LINE - LETTER))
	add_child(_label)
	hide()


## Devolve quanto tempo ela fica na tela.
func say(text: String, head: Vector2) -> float:
	_label.text = text
	_label.size = Vector2(minf(TEXT_WIDTH, (text.length() + 1) * LETTER), LETTER)
	size = Vector2(_label.size.x, LETTER + (_label.get_line_count() - 1) * LINE) + MARGIN * 2.0
	var x: float = clampf(head.x - size.x * 0.5, EDGE, SCREEN_WIDTH - EDGE - size.x)
	position = Vector2(x, maxf(TOP, head.y - size.y)).round()
	_left = BASE_SECONDS + text.length() * SECONDS_PER_LETTER
	queue_redraw()
	show()
	AudioBus.play(POP_SOUND)
	return _left


func _process(delta: float) -> void:
	_left -= delta / pace
	if _left <= 0.0:
		hide()
