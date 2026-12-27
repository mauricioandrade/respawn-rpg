class_name GearGate
extends RouteGate
## Porta de pedra presa por uma engrenagem enferrujada. O solvente limpa, ela gira e a porta desce.

const DROPS: int = 3
const DROP_SECONDS: float = 0.4
const TURN_SECONDS: float = 1.5
const TURN_ANGLE: float = PI
const SMOKE_FRAMES: int = 8

@export var clean_gear: Texture2D
@export var smoke: Texture2D


func _play_opening() -> void:
	var drop: Node3D = $Drop
	var top: Vector3 = drop.position
	for i: int in DROPS:
		drop.position = top
		drop.show()
		var fall: Tween = create_tween().set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
		fall.tween_property(drop, "position:y", ($Gear as Node3D).position.y, DROP_SECONDS)
		await fall.finished
		drop.hide()
		_smoke()
	($Gear as Sprite3D).texture = clean_gear
	($Creak as AudioStreamPlayer).play()
	var turn: Tween = create_tween().set_parallel().set_trans(Tween.TRANS_SINE)
	turn.tween_property($Gear, "rotation:z", TURN_ANGLE, TURN_SECONDS)
	turn.tween_property($Door, "position", ($Lowered as Node3D).position, TURN_SECONDS)
	await turn.finished


func _show_open() -> void:
	($Gear as Sprite3D).texture = clean_gear
	($Gear as Node3D).rotation.z = TURN_ANGLE
	($Door as Node3D).position = ($Lowered as Node3D).position


func _smoke() -> void:
	var puff := Sprite3D.new()
	puff.texture = smoke
	puff.hframes = SMOKE_FRAMES
	puff.pixel_size = BattleUnit.PIXEL_SIZE * 0.5
	puff.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	puff.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	puff.position = ($Gear as Node3D).position + Vector3(0.0, 0.3, 0.3)
	add_child(puff)
	var tween: Tween = create_tween()
	tween.tween_property(puff, "frame", SMOKE_FRAMES - 1, DROP_SECONDS)
	tween.tween_callback(puff.queue_free)
