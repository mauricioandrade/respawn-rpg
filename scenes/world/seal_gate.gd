class_name SealGate
extends RouteGate
## Portão lacrado: o herói lê o mandado, bate o malhete três vezes e as portas obedecem.

const OPEN_SOUND: AudioStream = preload("res://assets/sons/ranger.wav")
const BLOWS: int = 3
const RAISE_SECONDS: float = 0.35
const BLOW_SECONDS: float = 0.1
const REST_SECONDS: float = 0.25
const RAISED_ANGLE: float = -0.9
const OPEN_SECONDS: float = 1.1
const OPEN_ANGLE: float = 1.75


func _play_opening() -> void:
	var gavel: Node3D = $Gavel
	gavel.rotation.z = RAISED_ANGLE
	gavel.show()
	for i: int in BLOWS:
		var blow: Tween = create_tween()
		blow.tween_property(gavel, "rotation:z", 0.0, BLOW_SECONDS).set_delay(REST_SECONDS)
		await blow.finished
		($Bang as AudioStreamPlayer).play()
		($Seal as Node3D).rotation.z = 0.12 * (1 if i % 2 == 0 else -1)
		if i < BLOWS - 1:
			await create_tween().tween_property(gavel, "rotation:z", RAISED_ANGLE, RAISE_SECONDS).finished
	($Seal as Node3D).hide()
	await create_tween().tween_interval(REST_SECONDS).finished
	gavel.hide()
	AudioBus.play(OPEN_SOUND)
	var doors: Tween = create_tween().set_parallel().set_trans(Tween.TRANS_SINE)
	doors.tween_property($DoorLeft, "rotation:y", OPEN_ANGLE, OPEN_SECONDS)
	doors.tween_property($DoorRight, "rotation:y", -OPEN_ANGLE, OPEN_SECONDS)
	await doors.finished


func _show_open() -> void:
	($Seal as Node3D).hide()
	($DoorLeft as Node3D).rotation.y = OPEN_ANGLE
	($DoorRight as Node3D).rotation.y = -OPEN_ANGLE
