class_name SaveData
extends RefCounted
## Conteúdo de um save e a conversão de e para JSON.

const VERSION: int = 1

var hero_id: StringName
var mode_id: StringName
var room_id: StringName
var spawn: StringName


func _init(hero: StringName, mode: StringName, room: StringName, arrival: StringName) -> void:
	hero_id = hero
	mode_id = mode
	room_id = room
	spawn = arrival


func to_dictionary() -> Dictionary:
	return {
		"version": VERSION,
		"hero": String(hero_id),
		"mode": String(mode_id),
		"room": String(room_id),
		"spawn": String(spawn),
	}


## Devolve null se faltar algum campo ou se o tipo estiver errado.
static func from_dictionary(source: Dictionary) -> SaveData:
	for key: String in ["hero", "mode", "room", "spawn"]:
		var value: Variant = source.get(key)
		if not value is String or not (value as String).is_valid_ascii_identifier():
			return null
	return SaveData.new(source["hero"], source["mode"], source["room"], source["spawn"])
