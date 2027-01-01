class_name DoorOpening
extends RefCounted
## Anima uma porta trancada abrindo de um dos jeitos possíveis.

const OPEN_FRAME: int = 1
const JOLT_SECONDS: float = 0.12
const REST_SECONDS: float = 0.1

var _way: DoorWay
var _door: Sprite3D
## Onde os desenhos do caminho aparecem, com a origem no pé da porta.
var _stage: Node3D
var _sound: AudioStreamPlayer
var _creak: AudioStreamPlayer


func _init(way: DoorWay, door: Sprite3D, stage: Node3D, sound: AudioStreamPlayer, creak: AudioStreamPlayer) -> void:
	_way = way
	_door = door
	_stage = stage
	_sound = sound
	_creak = creak


## Use com await.
func play() -> void:
	_sound.stream = _way.sound
	for i: int in _way.repeats:
		var picture: Sprite3D = _picture(i)
		if _way.sound != null:
			_sound.play()
		_animate(picture)
		await _travel(picture, i)
		await _jolt()
		if not _way.stays:
			picture.queue_free()
		await _stage.create_tween().tween_interval(REST_SECONDS).finished
	_creak.play()
	_door.frame = OPEN_FRAME


## Já aberta ao entrar na sala.
func show_open() -> void:
	_door.frame = OPEN_FRAME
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
	_stage.add_child(picture)
	return picture


func _animate(picture: Sprite3D) -> void:
	if _way.frames > 1:
		picture.create_tween().tween_property(picture, "frame", _way.frames - 1, _way.seconds)


## Leva o desenho pelo caminho, em velocidade constante.
func _travel(picture: Sprite3D, repeat: int) -> void:
	if _way.path.size() == 1:
		await _stage.create_tween().tween_interval(_way.seconds).finished
		return
	var length: float = 0.0
	for i: int in range(1, _way.path.size()):
		length += _way.path[i - 1].distance_to(_way.path[i])
	for i: int in range(1, _way.path.size()):
		var way: Vector3 = _way.path[i] - _way.path[i - 1]
		if _way.points_ahead:
			picture.rotation.z = atan2(way.y, way.x)
		var part: float = _way.seconds * way.length() / length
		var tween: Tween = _stage.create_tween()
		await tween.tween_property(picture, "position", _way.path[i] + _way.step * repeat, part).finished


func _jolt() -> void:
	var place: Vector3 = _door.position
	var tween: Tween = _stage.create_tween()
	tween.tween_property(_door, "position", place + _way.jolt, JOLT_SECONDS)
	tween.tween_property(_door, "position", place, JOLT_SECONDS)
	await tween.finished
