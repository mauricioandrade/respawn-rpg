class_name BattleCamera
extends Camera3D
## Treme nos impactos e se aproxima nos golpes fortes. Volta sempre ao lugar.

const SHAKE_FADE: float = 1.7
const SHAKE_LIMIT: float = 0.8
const ZOOM_FOV: float = 3.2
const ZOOM_SLIDE: float = 0.14
const HOLD: float = 0.3

var _shake: float = 0.0
var _home: Vector3
var _home_fov: float
var _tween: Tween


func _ready() -> void:
	_home = position
	_home_fov = fov


func _process(delta: float) -> void:
	_shake = maxf(0.0, _shake - SHAKE_FADE * delta * maxf(_shake, 0.12))
	if _shake < 0.01:
		_shake = 0.0
	h_offset = randf_range(-1.0, 1.0) * _shake * 0.5
	v_offset = randf_range(-1.0, 1.0) * _shake * 0.5


func shake(strength: float) -> void:
	_shake = minf(maxf(_shake, strength), SHAKE_LIMIT)


func approach(amount: float, place: Vector3, seconds: float) -> void:
	if _tween != null:
		_tween.kill()
	var slide: float = (place.x - _home.x) * ZOOM_SLIDE * amount
	_tween = create_tween()
	_tween.set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_OUT)
	_tween.tween_property(self, "fov", _home_fov - ZOOM_FOV * amount, maxf(seconds, 0.08))
	_tween.parallel().tween_property(self, "position:x", _home.x + slide, maxf(seconds, 0.08))
	_tween.tween_interval(HOLD)
	_tween.tween_property(self, "fov", _home_fov, 0.35).set_ease(Tween.EASE_IN_OUT)
	_tween.parallel().tween_property(self, "position:x", _home.x, 0.35).set_ease(Tween.EASE_IN_OUT)
