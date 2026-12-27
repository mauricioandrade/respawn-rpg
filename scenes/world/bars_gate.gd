class_name BarsGate
extends RouteGate
## Grade com a alavanca do outro lado: o espírito atravessa e puxa.

const SPIRIT_SOUND: AudioStream = preload("res://assets/sons/batalha/invoca.wav")
const LEVER_SOUND: AudioStream = preload("res://assets/sons/batalha/carimbo.wav")
const DROP_SOUND: AudioStream = preload("res://assets/sons/batalha/corrente.wav")
const SPIRIT_HEIGHT: float = 1.9
const FLIGHT_SECONDS: float = 0.9
const PULL_SECONDS: float = 0.35
const DROP_SECONDS: float = 0.8
const DROP: float = 3.7
const PULLED_ANGLE: float = 0.7

@export var spirit: Texture2D


func _play_opening() -> void:
	var ghost := Sprite3D.new()
	ghost.texture = spirit
	ghost.pixel_size = BattleUnit.PIXEL_SIZE
	ghost.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	ghost.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	add_child(ghost)
	ghost.global_position = (owner as Room).hero.global_position + Vector3(1.2, SPIRIT_HEIGHT, 0.0)
	var lever: Node3D = $Lever
	AudioBus.play(SPIRIT_SOUND)
	var tween: Tween = create_tween().set_trans(Tween.TRANS_SINE)
	tween.tween_property(ghost, "scale", Vector3.ONE, PULL_SECONDS).from(Vector3.ONE * 0.05)
	tween.tween_property(ghost, "position", lever.position + Vector3(0.0, 0.9, 0.3), FLIGHT_SECONDS)
	tween.tween_callback(AudioBus.play.bind(LEVER_SOUND))
	tween.tween_property(lever, "rotation:z", PULLED_ANGLE, PULL_SECONDS)
	tween.tween_property(ghost, "scale", Vector3(0.05, 1.6, 1.0), PULL_SECONDS)
	tween.tween_callback(ghost.queue_free)
	tween.tween_callback(AudioBus.play.bind(DROP_SOUND))
	tween.set_parallel().set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN)
	for bar: Node3D in _bars():
		tween.tween_property(bar, "position:y", bar.position.y - DROP, DROP_SECONDS).set_delay(PULL_SECONDS)
	await tween.finished


func _show_open() -> void:
	($Lever as Node3D).rotation.z = PULLED_ANGLE
	for bar: Node3D in _bars():
		bar.hide()


func _bars() -> Array[Node]:
	return get_children().filter(
		func(node: Node) -> bool: return node.name.begins_with("Bar") or node.name.begins_with("Cross")
	)
