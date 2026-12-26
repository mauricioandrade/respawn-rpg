class_name SaveData
extends RefCounted
## Conteúdo de um save e a conversão de e para JSON.
## Versão 1: só herói, modo e lugar. Versão 2: também o progresso.

const VERSION: int = 2

var hero_id: StringName
var mode_id: StringName
var room_id: StringName
var spawn: StringName
## Null em um save da versão 1: a campanha continua no mesmo lugar, com progresso novo.
var progress: ProgressSnapshot


func _init(
	hero: StringName,
	mode: StringName,
	room: StringName,
	arrival: StringName,
	saved_progress: ProgressSnapshot = null
) -> void:
	hero_id = hero
	mode_id = mode
	room_id = room
	spawn = arrival
	progress = saved_progress


func to_dictionary() -> Dictionary:
	var content: Dictionary = {
		"version": VERSION if progress != null else 1,
		"hero": String(hero_id),
		"mode": String(mode_id),
		"room": String(room_id),
		"spawn": String(spawn),
	}
	if progress != null:
		content["progress"] = progress.to_dictionary()
	return content


## Devolve null se faltar algum campo ou se o tipo estiver errado.
static func from_dictionary(source: Dictionary) -> SaveData:
	for key: String in ["hero", "mode", "room", "spawn"]:
		var value: Variant = source.get(key)
		if not value is String or not (value as String).is_valid_ascii_identifier():
			return null
	var saved_progress: ProgressSnapshot = null
	if source["version"] >= 2.0:
		if not source.get("progress") is Dictionary:
			return null
		saved_progress = ProgressSnapshot.from_dictionary(source["progress"])
		if saved_progress == null:
			return null
	return SaveData.new(source["hero"], source["mode"], source["room"], source["spawn"], saved_progress)
