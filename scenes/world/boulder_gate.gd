class_name BoulderGate
extends RouteGate
## Bloco caído: vai para trás aos empurrões, até liberar a passagem.

const SHOVE_SOUND: AudioStream = preload("res://assets/sons/mundo/arrasta.wav")
const SHOVES: int = 3
const SHOVE_LENGTH: float = 1.1
const SHOVE_SECONDS: float = 0.4
const REST_SECONDS: float = 0.25


func _play_opening() -> void:
	var fall: Tween = create_tween().set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
	fall.tween_property($Rubble, "position", Vector3(1.2, 0.2, 0.7), SHOVE_SECONDS)
	var push: Tween = create_tween().set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)
	for i: int in SHOVES:
		push.tween_callback(AudioBus.play.bind(SHOVE_SOUND))
		push.tween_property($Boulder, "position:z", -SHOVE_LENGTH, SHOVE_SECONDS).as_relative()
		push.tween_interval(REST_SECONDS)
	await push.finished


func _show_open() -> void:
	($Rubble as Node3D).position = Vector3(1.2, 0.2, 0.7)
	($Boulder as Node3D).position.z -= SHOVES * SHOVE_LENGTH
