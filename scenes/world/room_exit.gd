class_name RoomExit
extends Area3D
## Saída na borda da sala: leva o herói ao ponto de chegada de outra sala.

@export_file("*.tscn") var target_room: String
@export var target_spawn: StringName


func _ready() -> void:
	body_entered.connect(_on_body_entered)


func _on_body_entered(body: Node3D) -> void:
	var hero := body as Hero
	if hero != null:
		SceneRouter.go_to_room(target_room, target_spawn, hero.facing)
