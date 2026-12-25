class_name BattleRequest
extends RefCounted
## Quem enfrentar e para onde voltar no mapa depois da luta.

var enemies: Array[EnemyData]
var room_path: String
var encounter_id: StringName
var encounter_position: Vector3
var hero_position: Vector3
var is_retry: bool = false


func _init(enemy_list: Array[EnemyData], room: String, hero_place: Vector3) -> void:
	enemies = enemy_list
	room_path = room
	hero_position = hero_place
	encounter_position = hero_place
