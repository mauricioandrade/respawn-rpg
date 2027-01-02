class_name HiddenPlace
extends Node3D
## Lugar escondido: cada herói abre com a própria habilidade e acha o que alguém deixou ali.

const PIXEL_SIZE: float = 0.04
const BODY_HEIGHT: float = 2.0
const BODY_DEPTH: float = 0.6
const FOUND_SOUND: AudioStream = preload("res://assets/sons/mundo/aprende.wav")
const RISE_SECONDS: float = 0.7
const TAKE_SECONDS: float = 0.4
const HAND: Vector3 = Vector3(0.0, 1.6, 0.0)

@export var data: HiddenPlaceData
@export var point: ExaminePoint
## Um por habilidade de mapa.
@export var ways: Array[DoorWay] = []

var _opening: DoorOpening

@onready var _door: Sprite3D = $Door
@onready var _thing: Sprite3D = $Thing


func _ready() -> void:
	_door.texture = data.picture
	_door.pixel_size = PIXEL_SIZE
	_door.position.y = data.picture.get_height() * PIXEL_SIZE / 2.0
	var body := BoxShape3D.new()
	body.size = Vector3(data.picture.get_width() / float(_door.hframes) * PIXEL_SIZE, BODY_HEIGHT, BODY_DEPTH)
	($Body/Shape as CollisionShape3D).shape = body
	($Creak as AudioStreamPlayer).stream = data.open_sound
	_thing.texture = data.thing
	_thing.hide()
	var way: DoorWay = _way_of(GameState.hero_or_default().map_ability)
	_opening = DoorOpening.new(way, _door, $Stage, $Sound, $Creak)
	if GameState.progress.is_cleared(data.id):
		point.is_active = false
		($Glow as Node3D).hide()
		_opening.show_open()
	else:
		point.action = way.action
		point.used.connect(_on_used)


func _way_of(ability: StringName) -> DoorWay:
	for way: DoorWay in ways:
		if way.ability == ability:
			return way
	push_error("Nenhum jeito de abrir %s com %s." % [data.id, ability])
	return ways[0]


func _on_used() -> void:
	var room := owner as Room
	point.is_active = false
	room.hero.stop()
	room.hide_foes_in_front_of(global_position)
	await room.hero.step_aside(($Aside as Node3D).global_position, global_position)
	await _opening.play()
	($Glow as Node3D).hide()
	await _bring_out()
	await room.talk(data.found)
	# Só agora: quem sai do jogo no meio encontra o lugar fechado e não perde a conversa.
	GameState.progress.coins += data.coins
	GameState.progress.clear(data.id)
	GameState.save()
	room.refresh_status()
	room.hero.stop()
	await _hand_over(room.hero)
	GameState.refresh_achievements()
	room.show_foes()
	room.hero.resume()


## O que estava guardado sai lá de dentro e fica à vista durante a conversa.
func _bring_out() -> void:
	var place: Vector3 = _thing.position
	_thing.position = Vector3(place.x, place.y / 2.0, _door.position.z + 0.1)
	_thing.show()
	AudioBus.play(FOUND_SOUND, 0.0, false)
	await create_tween().set_trans(Tween.TRANS_SINE).tween_property(_thing, "position", place, RISE_SECONDS).finished


func _hand_over(hero: Hero) -> void:
	var tween: Tween = create_tween().set_parallel().set_trans(Tween.TRANS_SINE)
	tween.tween_property(_thing, "global_position", hero.global_position + HAND, TAKE_SECONDS)
	tween.tween_property(_thing, "scale", Vector3.ONE * 0.1, TAKE_SECONDS)
	await tween.finished
	_thing.hide()
