class_name PressRing
extends Control
## O anel do No Ponto: fecha no alvo e encosta na hora do golpe.
## Conta o tempo de quem joga, igual com a luta em 1x ou 2x, e para com o jogo pausado.

signal judged

## Quanto antes do golpe ele aparece. Golpe mais rápido que isso espera o anel.
const LEAD: float = 0.5
const TARGET_RADIUS: float = 11.0
const START_RADIUS: float = 42.0
const WAITING := Color("fff3a6")
const PRESSED := Color("ffffff")
const EARLY := Color("8a8fa8")
const INK := Color(0.05, 0.04, 0.09, 0.7)

var _before: float
var _after: float
## Velocidade da luta. Pode mudar nas opções com o anel aberto.
var pace: float = 1.0
var _clock: float = 0.0
var _impact: float = 0.0
## Instante do primeiro aperto. Os outros não contam.
var _press: float = INF
var _has_landed: bool = false
var _is_open: bool = false
var _place: Callable


func _init(config: CombatConfig) -> void:
	_before = config.press_before
	_after = config.press_after
	mouse_filter = MOUSE_FILTER_IGNORE
	hide()


## seconds: tempo até o golpe acertar, no relógio da luta. place: devolve o centro do alvo na tela.
## Devolve quanto o golpe precisa esperar, no mesmo relógio, para dar tempo de ver o anel.
func begin(seconds: float, at_pace: float, place: Callable) -> float:
	pace = at_pace
	_place = place
	_clock = 0.0
	_impact = maxf(seconds / pace, LEAD)
	_press = INF
	_has_landed = false
	_is_open = true
	_follow()
	return _impact * pace - seconds


## Na hora em que o golpe acerta. Devolve se o botão foi apertado no ponto.
func land() -> bool:
	# Vale o momento em que a tela mostrou o golpe, e não a previsão.
	_impact = _clock
	_has_landed = true
	if _press == INF:
		await judged
	_is_open = false
	hide()
	return _press >= _impact - _before and _press <= _impact + _after


func _process(delta: float) -> void:
	if not _is_open:
		return
	_clock += delta / pace
	if _has_landed and _clock > _impact + _after:
		judged.emit()
		return
	_follow()


func _unhandled_input(event: InputEvent) -> void:
	if not _is_open or not _is_showing() or not _confirms(event):
		return
	get_viewport().set_input_as_handled()
	if _press < INF:
		return
	_press = _clock
	queue_redraw()
	if _has_landed:
		judged.emit()


func _confirms(event: InputEvent) -> bool:
	var button := event as InputEventMouseButton
	if button != null:
		return button.pressed and button.button_index == MOUSE_BUTTON_LEFT
	return event.is_action_pressed("ui_accept") or event.is_action_pressed("interact")


# Aperto antes de o anel aparecer não gasta a chance.
func _is_showing() -> bool:
	return _has_landed or _impact - _clock <= LEAD


func _follow() -> void:
	visible = _is_showing()
	position = (_place.call() as Vector2).round()
	queue_redraw()


func _draw() -> void:
	var color: Color = WAITING
	if _press < INF:
		color = PRESSED if _press >= _impact - _before else EARLY
	# Depois do aperto o anel para onde estava.
	var left: float = clampf((_impact - minf(_clock, _press)) / LEAD, 0.0, 1.0)
	var radius: float = lerpf(TARGET_RADIUS, START_RADIUS, left)
	for circle: float in [TARGET_RADIUS, radius]:
		_draw_circle(circle, INK, 3.0)
	_draw_circle(TARGET_RADIUS, Color(color, 0.55), 1.0)
	_draw_circle(radius, color, 1.0)


# Ponto a ponto, no mesmo tamanho de pixel do resto da interface.
func _draw_circle(radius: float, color: Color, dot: float) -> void:
	var drawn: Dictionary[Vector2, bool] = {}
	var steps: int = ceili(TAU * radius)
	for i: int in steps:
		var point: Vector2 = (Vector2.from_angle(TAU * i / steps) * radius).round()
		if point not in drawn:
			drawn[point] = true
			draw_rect(Rect2(point - Vector2.ONE * floorf(dot / 2.0), Vector2.ONE * dot), color)
