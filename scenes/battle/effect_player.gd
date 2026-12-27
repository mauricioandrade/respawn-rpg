class_name EffectPlayer
extends Node3D
## Toca um EffectData: movimento de quem age, desenhos, sons, luz, fagulhas, câmera e fundo escuro.
## Tudo aqui dentro para junto quando o palco congela no impacto.

const LIGHT_SECONDS: float = 0.45
const DIM_SECONDS: float = 0.18
const DIM_SUN: float = 0.65
## Quanto o fundo continua escuro depois do resultado.
const AFTERGLOW: float = 0.55

var _dim: float = 0.0
var _dim_tween: Tween
var _sun_energy: float

@onready var _camera: BattleCamera = $"../../Camera3D"
@onready var _sun: DirectionalLight3D = $"../../Ambience/Sun"
@onready var _backdrop: MeshInstance3D = $Backdrop
@onready var _backdrop_material: StandardMaterial3D = _backdrop.get_surface_override_material(0)


func _ready() -> void:
	_sun_energy = _sun.light_energy


## Volta quando o resultado deve aparecer; os desenhos continuam até o fim deles.
func play(effect: EffectData, source: BattleUnit, targets: Array[BattleUnit]) -> void:
	if effect.dim > 0.0:
		_darken(effect.dim, effect.hit_time)
	if effect.zoom > 0.0:
		_camera.approach(effect.zoom, _center(source, targets), effect.hit_time)
	match effect.motion:
		EffectData.Motion.CAST:
			source.cast(effect.release_time)
		EffectData.Motion.STRIKE:
			source.strike(effect, targets[0])
	for step: EffectStep in effect.steps:
		for copy: int in step.copies:
			_schedule(step, step.start + copy * step.interval, copy == 0, source, targets)
	await wait(effect.hit_time)


## Espera que também para quando o palco congela.
func wait(seconds: float) -> void:
	var tween: Tween = create_tween()
	tween.tween_interval(maxf(seconds, 0.01))
	await tween.finished


func _schedule(
	step: EffectStep, delay: float, is_first: bool, source: BattleUnit, targets: Array[BattleUnit]
) -> void:
	if delay <= 0.0:
		_show_step(step, is_first, source, targets)
		return
	var tween: Tween = create_tween()
	tween.tween_interval(delay)
	tween.tween_callback(_show_step.bind(step, is_first, source, targets))


func _show_step(step: EffectStep, is_first: bool, source: BattleUnit, targets: Array[BattleUnit]) -> void:
	if step.sound != null and (is_first or step.repeats_sound):
		AudioBus.play(step.sound, step.volume)
	# x positivo é a direção do adversário, seja quem for que age.
	var mirror := Vector3(source.forward, 1.0, 1.0)
	var places: Array[BattleUnit] = targets
	if step.place == EffectStep.Place.SOURCE:
		places = [source]
	for unit: BattleUnit in places:
		var from: Vector3 = unit.point(step.anchor)
		var to: Vector3 = from
		if step.place == EffectStep.Place.TRAVEL:
			from = source.point(step.anchor)
			to = unit.point(0.5)
		else:
			to += (step.offset + step.drift) * mirror
		from += step.offset * mirror + _scatter(step.spread)
		to += _scatter(step.spread)
		if step.is_flat:
			from.y = maxf(from.y, 0.04)
			to.y = maxf(to.y, 0.04)
		if step.sheet != null:
			var sprite := EffectSprite.new()
			add_child(sprite)
			sprite.setup(step, from, to, source.forward)
		if is_first:
			_show_impact(step, from + Vector3.UP * _middle(step))
	if is_first and step.shake > 0.0:
		_camera.shake(step.shake)


# Desenho apoiado no chão tem o clarão e as fagulhas na altura do corpo.
func _middle(step: EffectStep) -> float:
	return 1.0 if step.stands or step.is_flat else 0.0


func _show_impact(step: EffectStep, place: Vector3) -> void:
	if step.light_energy > 0.0:
		var light := OmniLight3D.new()
		light.light_color = step.light_color
		light.light_energy = step.light_energy
		light.omni_range = 8.0
		light.position = place + Vector3(0.0, 0.3, 1.4)
		add_child(light)
		var tween: Tween = light.create_tween()
		tween.tween_property(light, "light_energy", 0.0, maxf(LIGHT_SECONDS, step.duration))
		tween.tween_callback(light.queue_free)
	if step.sparks > 0:
		_throw_sparks(step, place)


func _throw_sparks(step: EffectStep, place: Vector3) -> void:
	var material := StandardMaterial3D.new()
	material.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	material.albedo_color = step.spark_color * 1.6
	var cube := BoxMesh.new()
	cube.size = Vector3.ONE * 0.12
	cube.material = material
	var shrink := Curve.new()
	shrink.add_point(Vector2(0.0, 1.0))
	shrink.add_point(Vector2(1.0, 0.0))
	var sparks := CPUParticles3D.new()
	sparks.mesh = cube
	sparks.one_shot = true
	sparks.explosiveness = 1.0
	sparks.amount = step.sparks
	sparks.lifetime = 0.65
	sparks.direction = Vector3(0.0, 1.0, 0.3)
	sparks.spread = 85.0
	sparks.gravity = Vector3(0.0, -13.0, 0.0)
	sparks.initial_velocity_min = step.spark_speed * 0.45
	sparks.initial_velocity_max = step.spark_speed
	sparks.scale_amount_curve = shrink
	sparks.position = place + Vector3(0.0, 0.0, 0.4)
	add_child(sparks)
	sparks.emitting = true
	sparks.finished.connect(sparks.queue_free)


func _darken(amount: float, seconds: float) -> void:
	if _dim_tween != null:
		_dim_tween.kill()
	_dim_tween = create_tween()
	_dim_tween.tween_method(_set_dim, _dim, amount, DIM_SECONDS)
	_dim_tween.tween_interval(maxf(0.0, seconds - DIM_SECONDS) + AFTERGLOW)
	_dim_tween.tween_method(_set_dim, amount, 0.0, DIM_SECONDS * 2.0)


func _set_dim(amount: float) -> void:
	_backdrop.visible = amount > 0.0
	# A mistura é em luz linear: sem a curva, metade do escuro quase não aparece.
	_backdrop_material.albedo_color.a = 1.0 - pow(1.0 - amount, 2.2)
	_dim = amount
	_sun.light_energy = _sun_energy * (1.0 - DIM_SUN * amount)


func _center(source: BattleUnit, targets: Array[BattleUnit]) -> Vector3:
	return targets[0].point(0.5) if not targets.is_empty() else source.point(0.5)


func _scatter(spread: Vector3) -> Vector3:
	return Vector3(
		randf_range(-spread.x, spread.x), randf_range(-spread.y, spread.y), randf_range(-spread.z, spread.z)
	)
