class_name BridgeGate
extends RouteGate
## Ponte levantada, presa por uma corda no alto. A flecha sai torta, bate em tudo e corta a corda.

const FALL_SOUND: AudioStream = preload("res://assets/sons/batalha/porta.wav")
const HAND := Vector3(0.0, 1.8, 0.3)
const ARROW_SPEED: float = 20.0
const FALL_SECONDS: float = 0.7
const LOWERED_ANGLE: float = -PI / 2.0

@export var arrow: Texture2D


func _play_opening() -> void:
	var shot := Sprite3D.new()
	shot.texture = arrow
	shot.pixel_size = BattleUnit.PIXEL_SIZE
	shot.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	shot.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	add_child(shot)
	shot.global_position = (owner as Room).hero.global_position + HAND
	for bounce: Node3D in $Bounces.get_children():
		var way: Vector3 = bounce.global_position - shot.global_position
		# A flecha do desenho aponta para a direita.
		shot.rotation.z = atan2(way.y, way.x)
		await create_tween().tween_property(
			shot, "global_position", bounce.global_position, way.length() / ARROW_SPEED
		).finished
		($Ping as AudioStreamPlayer).play()
	shot.queue_free()
	_cut_rope()
	AudioBus.play(FALL_SOUND)
	var fall: Tween = create_tween().set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BOUNCE)
	await fall.tween_property($Plank, "rotation:x", LOWERED_ANGLE, FALL_SECONDS).finished


func _show_open() -> void:
	_cut_rope()
	($Plank as Node3D).rotation.x = LOWERED_ANGLE


func _cut_rope() -> void:
	($Rope as Node3D).hide()
	($RopeEnd as Node3D).show()
