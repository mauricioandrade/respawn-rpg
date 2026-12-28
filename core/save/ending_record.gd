class_name EndingRecord
extends RefCounted
## Os finais que cada herói já viu. É do jogador, e não de uma campanha.

const VERSION: int = 1

var saw_true_ending: bool = false

var _seen: Dictionary[StringName, Array] = {}


## Volta o registro de um JSON. O que não fizer sentido fica de fora.
static func from_dictionary(content: Dictionary) -> EndingRecord:
	var record := EndingRecord.new()
	var saw: Variant = content.get("true_ending")
	record.saw_true_ending = saw is bool and saw
	var heroes: Variant = content.get("heroes")
	if heroes is Dictionary:
		for hero: Variant in heroes:
			if hero is String and heroes[hero] is Array:
				for ending: Variant in heroes[hero]:
					if ending is String:
						record.add(StringName(hero), StringName(ending))
	return record


func to_dictionary() -> Dictionary:
	return {"version": VERSION, "true_ending": saw_true_ending, "heroes": _seen}


func add(hero_id: StringName, ending_id: StringName) -> void:
	var seen: Array = _seen.get_or_add(hero_id, [])
	if ending_id not in seen:
		seen.append(ending_id)


func has_finished(hero_id: StringName) -> bool:
	return not _seen.get(hero_id, []).is_empty()


## Algum herói já viu este final?
func has_seen(ending_id: StringName) -> bool:
	return _seen.values().any(func(seen: Array) -> bool: return ending_id in seen)


func finished_among(hero_ids: Array[StringName]) -> int:
	return hero_ids.filter(has_finished).size()


func has_all(hero_ids: Array[StringName]) -> bool:
	return finished_among(hero_ids) == hero_ids.size()
