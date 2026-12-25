class_name Room
extends Node3D
## Sala do mapa. Os pontos de chegada são os Marker3D dentro de Spawns.

@export var hero: Hero
@export var camera: RoomCamera


func _ready() -> void:
	var points: Array[ExaminePoint] = []
	points.assign($ExaminePoints.get_children())
	($ExamineUI as ExamineUI).setup(hero, camera, points)


func place_hero(spawn: StringName, facing: Facing.Direction) -> void:
	var marker: Marker3D = get_node_or_null("Spawns/%s" % spawn)
	if marker == null:
		push_warning("Ponto de chegada %s não existe em %s; usando o primeiro." % [spawn, name])
		marker = $Spawns.get_child(0)
	hero.global_position = marker.global_position
	hero.reset_physics_interpolation()
	hero.facing = facing
	camera.snap_to_target()
