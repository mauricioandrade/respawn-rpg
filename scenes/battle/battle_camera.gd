class_name BattleCamera
extends Camera3D
## Abre no chefe, se aproxima nos golpes fortes e treme nos impactos. Volta sempre ao lugar.
## Nas opções dá para deixá-la parada.

const SHAKE_FADE: float = 1.7
const SHAKE_LIMIT: float = 0.8
const ZOOM_FOV: float = 3.2
const ZOOM_SLIDE: float = 0.14
const HOLD: float = 0.3
## No impacto pesado ela dá um tranco para a frente, em graus de FOV, e solta.
const KICK_FOV: float = 1.6
const KICK_FADE: float = 9.0
## Chegada do chefe: começa perto dele e abre até o lugar de sempre.
const OPENING_FOV: float = 7.0
## Sobe um pouco, para a cabeça dos grandes caber.
const OPENING_RISE: float = 1.1
const OPENING_SLIDE: float = 0.55
const OPENING_HOLD: float = 0.45
const OPENING_SECONDS: float = 1.0

var _shake: float = 0.0
var _kick: float = 0.0
var _home: Vector3
var _home_fov: float
# FOV sem o tranco, que soma por cima da aproximação.
var _zoom_fov: float
var _tween: Tween


func _ready() -> void:
	_home = position
	_home_fov = fov
	_zoom_fov = fov


func _process(delta: float) -> void:
	_shake = maxf(0.0, _shake - SHAKE_FADE * delta * maxf(_shake, 0.12))
	if _shake < 0.01:
		_shake = 0.0
	_kick = lerpf(_kick, 0.0, minf(1.0, KICK_FADE * delta))
	h_offset = randf_range(-1.0, 1.0) * _shake * 0.5
	v_offset = randf_range(-1.0, 1.0) * _shake * 0.5
	fov = _zoom_fov - _kick


func shake(strength: float) -> void:
	if Settings.data.moves_camera:
		_shake = minf(maxf(_shake, strength), SHAKE_LIMIT)


func kick() -> void:
	if Settings.data.moves_camera:
		_kick = KICK_FOV


func approach(amount: float, place: Vector3, seconds: float) -> void:
	if not Settings.data.moves_camera:
		return
	var slide: float = (place.x - _home.x) * ZOOM_SLIDE * amount
	_restart()
	_tween.set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_OUT)
	_tween.tween_property(self, "_zoom_fov", _home_fov - ZOOM_FOV * amount, maxf(seconds, 0.08))
	_tween.parallel().tween_property(self, "position:x", _home.x + slide, maxf(seconds, 0.08))
	_tween.tween_interval(HOLD)
	_return_home(0.35)


## Já começa perto de quem chegou, antes do primeiro quadro.
func stand_before(place: Vector3) -> void:
	if not Settings.data.moves_camera:
		return
	_zoom_fov = _home_fov - OPENING_FOV
	fov = _zoom_fov
	position = Vector3(lerpf(_home.x, place.x, OPENING_SLIDE), _home.y + OPENING_RISE, _home.z)


## Abre para a luta e espera terminar.
func open() -> void:
	if position == _home:
		return
	_restart()
	_tween.tween_interval(OPENING_HOLD)
	_return_home(OPENING_SECONDS)
	await _tween.finished


func _restart() -> void:
	if _tween != null:
		_tween.kill()
	_tween = create_tween()


func _return_home(seconds: float) -> void:
	_tween.set_trans(Tween.TRANS_CUBIC)
	_tween.tween_property(self, "_zoom_fov", _home_fov, seconds).set_ease(Tween.EASE_IN_OUT)
	_tween.parallel().tween_property(self, "position", _home, seconds).set_ease(Tween.EASE_IN_OUT)
