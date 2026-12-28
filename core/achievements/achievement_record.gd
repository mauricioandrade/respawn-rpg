class_name AchievementRecord
extends RefCounted
## Conquistas já ganhas e as contagens que levam a elas. É do jogador, e não de uma campanha.

const VERSION: int = 1

var _unlocked: Array[StringName] = []
var _counts: Dictionary[StringName, int] = {}


## Volta o registro de um JSON. O que não fizer sentido fica de fora.
static func from_dictionary(content: Dictionary) -> AchievementRecord:
	var record := AchievementRecord.new()
	var unlocked: Variant = content.get("unlocked")
	if unlocked is Array:
		for id: Variant in unlocked:
			if id is String:
				record.unlock(StringName(id))
	var counts: Variant = content.get("counts")
	if counts is Dictionary:
		for key: Variant in counts:
			if key is String and counts[key] is float and counts[key] >= 0.0 and is_finite(counts[key]):
				record._counts[StringName(key)] = int(counts[key])
	return record


func to_dictionary() -> Dictionary:
	return {"version": VERSION, "unlocked": _unlocked, "counts": _counts}


func unlock(id: StringName) -> void:
	if not has(id):
		_unlocked.append(id)


func has(id: StringName) -> bool:
	return id in _unlocked


func add_to(key: StringName) -> void:
	_counts[key] = count(key) + 1


func count(key: StringName) -> int:
	return _counts.get(key, 0)
