class_name SchoolDoor
extends RouteGate
## Passagem trancada (porta, cerca ou cortina de areia) que três heróis sabem abrir, cada um com a sua habilidade de mapa.

const OPEN_FRAME: int = 1
const JOLT_SECONDS: float = 0.12
const REST_SECONDS: float = 0.1

@export var ways: Array[DoorWay] = []

var _way: DoorWay


func _ready() -> void:
	var known: StringName = GameState.hero_or_default().map_ability
	for way: DoorWay in ways:
		if way.ability == known:
			_way = way
			ability = way.ability
			action = way.action
	super()


func _play_opening() -> void:
	($Sound as AudioStreamPlayer).stream = _way.sound
	for i: int in _way.repeats:
		var picture: Sprite3D = _picture(i)
		if _way.sound != null:
			($Sound as AudioStreamPlayer).play()
		_animate(picture)
		await _travel(picture, i)
		await _jolt()
		if not _way.stays:
			picture.queue_free()
		await create_tween().tween_interval(REST_SECONDS).finished
	($Creak as AudioStreamPlayer).play()
	($Door as Sprite3D).frame = OPEN_FRAME


func _show_open() -> void:
	($Door as Sprite3D).frame = OPEN_FRAME
	if _way != null and _way.stays:
		for i: int in _way.repeats:
			_picture(i).position = _way.path.back() + _way.step * i


func _picture(repeat: int) -> Sprite3D:
	var picture := Sprite3D.new()
	picture.texture = _way.sheet
	picture.hframes = _way.frames
	picture.pixel_size = _way.pixel_size
	picture.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	picture.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	picture.position = _way.path[0] + _way.step * repeat
	add_child(picture)
	return picture


func _animate(picture: Sprite3D) -> void:
	if _way.frames > 1:
		picture.create_tween().tween_property(picture, "frame", _way.frames - 1, _way.seconds)


## Leva o desenho pelo caminho, em velocidade constante.
func _travel(picture: Sprite3D, repeat: int) -> void:
	if _way.path.size() == 1:
		await create_tween().tween_interval(_way.seconds).finished
		return
	var length: float = 0.0
	for i: int in range(1, _way.path.size()):
		length += _way.path[i - 1].distance_to(_way.path[i])
	for i: int in range(1, _way.path.size()):
		var way: Vector3 = _way.path[i] - _way.path[i - 1]
		if _way.points_ahead:
			picture.rotation.z = atan2(way.y, way.x)
		var part: float = _way.seconds * way.length() / length
		await create_tween().tween_property(picture, "position", _way.path[i] + _way.step * repeat, part).finished


func _jolt() -> void:
	var door: Node3D = $Door
	var place: Vector3 = door.position
	var tween: Tween = create_tween()
	tween.tween_property(door, "position", place + _way.jolt, JOLT_SECONDS)
	tween.tween_property(door, "position", place, JOLT_SECONDS)
	await tween.finished
