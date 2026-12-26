class_name EffectSprite
extends Sprite3D
## Um desenho de efeito: toca os quadros, anda pelo caminho e some sozinho.

var _step: EffectStep
var _from: Vector3
var _to: Vector3
var _age: float = 0.0
var _is_endless: bool = false


## forward é 1 para quem ataca para a direita e -1 para a esquerda.
func setup(step: EffectStep, from: Vector3, to: Vector3, forward: float, is_endless: bool = false) -> void:
	_step = step
	_from = from
	_to = to
	_is_endless = is_endless
	texture = step.sheet
	hframes = step.frames
	pixel_size = BattleUnit.PIXEL_SIZE
	texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	shaded = false
	cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	modulate = Color(step.glow, step.glow, step.glow)
	if step.is_flat:
		axis = Vector3.AXIS_Y
	if step.stands:
		offset.y = step.sheet.get_height() / 2.0
	# Quem voa já é virado pela direção do voo.
	flip_h = step.is_mirrored and forward < 0.0 and step.place != EffectStep.Place.TRAVEL
	_advance(0.0)


func _process(delta: float) -> void:
	_advance(delta)


func _advance(delta: float) -> void:
	_age += delta
	if _age >= _step.length() and not _is_endless:
		queue_free()
		return
	frame = _step.frame_at(_age)
	var progress: float = minf(_age / _step.length(), 1.0)
	position = _place_at(progress)
	if _step.place == EffectStep.Place.TRAVEL:
		var ahead: Vector3 = _place_at(progress + 0.02) - _place_at(progress - 0.02)
		rotation.z = atan2(ahead.y, ahead.x)
	if _step.grow_in > 0.0:
		scale = Vector3.ONE * clampf(_age / _step.grow_in, 0.05, 1.0)


func _place_at(progress: float) -> Vector3:
	var eased: float = progress * progress if _step.falls else progress
	return _from.lerp(_to, eased) + Vector3.UP * _step.arc * 4.0 * progress * (1.0 - progress)
