class_name GrateGate
extends RouteGate
## Grade pesada que caiu no vão. O herói ergue no braço, contando as repetições.

const LIFT_SECONDS: float = 0.55
const DROP_SECONDS: float = 0.2
const REST_SECONDS: float = 0.25

## Até onde a grade sobe em cada repetição. Na última, ela trava lá em cima.
@export var lifts: Array[float] = []


func _play_opening() -> void:
	var grate: Node3D = $Grate
	var count: Label3D = $Count
	count.show()
	for i: int in lifts.size():
		count.text = str(i + 1)
		var lift: Tween = create_tween().set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_QUAD)
		lift.tween_property(grate, "position:y", lifts[i], LIFT_SECONDS)
		await lift.finished
		if i < lifts.size() - 1:
			await create_tween().tween_property(grate, "position:y", 0.0, DROP_SECONDS).finished
		($Clang as AudioStreamPlayer).play()
		await create_tween().tween_interval(REST_SECONDS).finished
	count.hide()


func _show_open() -> void:
	($Grate as Node3D).position.y = lifts.back()
