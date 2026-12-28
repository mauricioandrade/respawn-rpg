class_name VictoryGate
extends Node3D
## Grade que se abre para quem já venceu um encontro, como o portão depois do chefe.

@export var encounter_id: StringName
@export var point: ExaminePoint
@export var exit: RoomExit


func _ready() -> void:
	refresh()


## Também depois de uma conversa que abre a passagem.
func refresh() -> void:
	var is_open: bool = GameState.progress.is_cleared(encounter_id)
	exit.monitoring = is_open
	point.is_active = not is_open
	($Closed/Shape as CollisionShape3D).disabled = is_open
	for part: Node in get_children():
		if part.name.begins_with("Bar") or part.name.begins_with("Cross"):
			(part as Node3D).visible = not is_open
