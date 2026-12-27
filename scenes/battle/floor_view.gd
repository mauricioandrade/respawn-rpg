class_name FloorView
extends Node3D
## O óleo e o fogo do chão, por baixo e em volta de quem luta.

const PUDDLE: Texture2D = preload("res://assets/texturas/poca_de_oleo.png")
const FIRE: Texture2D = preload("res://assets/efeitos/fogo.png")
const PUDDLE_SIZE := Vector2(18, 7)
const PUDDLE_PLACE := Vector3(-1.4, 0.03, -0.9)
## Atrás dos lutadores, altas; na frente, baixas, para não cobrir ninguém.
const BACK_FLAMES: Array[Vector3] = [
	Vector3(-9.4, 0, -2.9), Vector3(-7.2, 0, -3.7), Vector3(-5.3, 0, -3.2), Vector3(-3.4, 0, -3.8),
	Vector3(-1.2, 0, -3.3), Vector3(0.8, 0, -3.8), Vector3(2.6, 0, -3.1), Vector3(5.6, 0, -3.4),
]
const FRONT_FLAMES: Array[Vector3] = [
	Vector3(-8.6, 0, 0.7), Vector3(-5.9, 0, 1.4), Vector3(-2.7, 0, 1.2), Vector3(0.4, 0, 1.5), Vector3(3.1, 0, 0.9), Vector3(6.2, 0, 0.6),
]
const FRONT_SCALE: float = 0.45
const FIRE_FRAMES: int = 6
const FRAMES_PER_SECOND: float = 11.0
const LIGHT_COLOR := Color(1.0, 0.52, 0.2)
const LIGHT_ENERGY: float = 3.4
const SLIDE: float = 0.35

var _puddle := MeshInstance3D.new()
var _flames := Node3D.new()
var _lights: Array[OmniLight3D] = []
var _time: float = 0.0


func _ready() -> void:
	var mesh := PlaneMesh.new()
	mesh.size = PUDDLE_SIZE
	var material := StandardMaterial3D.new()
	material.albedo_texture = PUDDLE
	material.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	material.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA_SCISSOR
	material.roughness = 0.12
	material.metallic = 0.35
	mesh.material = material
	_puddle.mesh = mesh
	_puddle.position = PUDDLE_PLACE
	_puddle.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	add_child(_puddle)
	add_child(_flames)
	for place: Vector3 in BACK_FLAMES:
		_add_flame(place, 1.0 + 0.2 * sin(place.x * 2.0))
	for place: Vector3 in FRONT_FLAMES:
		_add_flame(place, FRONT_SCALE)
	for x: float in [-5.5, 2.5]:
		var light := OmniLight3D.new()
		light.position = Vector3(x, 1.6, 0.6)
		light.light_color = LIGHT_COLOR
		light.omni_range = 9.0
		_flames.add_child(light)
		_lights.append(light)
	_puddle.hide()
	_flames.hide()


func _process(delta: float) -> void:
	if not _flames.visible:
		return
	_time += delta
	for child: Node in _flames.get_children():
		var flame := child as Sprite3D
		if flame != null:
			flame.frame = int(_time * FRAMES_PER_SECOND + absf(flame.position.x) * 1.7) % FIRE_FRAMES
	for light: OmniLight3D in _lights:
		light.light_energy = LIGHT_ENERGY * (0.88 + 0.12 * sin(_time * 11.0 + light.position.x))


func show_state(state: FloorData.State) -> void:
	var was_dry: bool = not _puddle.visible
	var was_burning: bool = _flames.visible
	_puddle.visible = state != FloorData.State.CLEAN
	_flames.visible = state == FloorData.State.FIRE
	if _puddle.visible and was_dry:
		_grow(_puddle, Vector3(0.1, 1.0, 0.1))
	if _flames.visible and not was_burning:
		_grow(_flames, Vector3(1.0, 0.1, 1.0))


func _grow(node: Node3D, from: Vector3) -> void:
	node.scale = from
	node.create_tween().tween_property(node, "scale", Vector3.ONE, SLIDE).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)


func _add_flame(place: Vector3, size: float) -> void:
	var flame := Sprite3D.new()
	flame.texture = FIRE
	flame.hframes = FIRE_FRAMES
	flame.pixel_size = BattleUnit.PIXEL_SIZE * size
	flame.offset = Vector2(0, 30)
	flame.position = place
	flame.modulate = Color(1.3, 1.3, 1.3)
	flame.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	flame.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	flame.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	_flames.add_child(flame)
