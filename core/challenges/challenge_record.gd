class_name ChallengeRecord
extends RefCounted
## O melhor de cada herói na Fila dos Vencidos. É do jogador, e não de uma campanha.

const VERSION: int = 1

var _best_turns: Dictionary[StringName, int] = {}


## Volta o registro de um JSON. O que não fizer sentido fica de fora.
static func from_dictionary(content: Dictionary) -> ChallengeRecord:
	var record := ChallengeRecord.new()
	var turns: Variant = content.get("queue_turns")
	if turns is Dictionary:
		for hero: Variant in turns:
			if hero is String and turns[hero] is float and turns[hero] >= 1.0 and is_finite(turns[hero]):
				record.add(StringName(hero), int(turns[hero]))
	return record


func to_dictionary() -> Dictionary:
	return {"version": VERSION, "queue_turns": _best_turns}


func has_finished(hero_id: StringName) -> bool:
	return hero_id in _best_turns


## Zero: nunca terminou.
func best_turns(hero_id: StringName) -> int:
	return _best_turns.get(hero_id, 0)


func add(hero_id: StringName, turns: int) -> void:
	_best_turns[hero_id] = mini(turns, _best_turns.get(hero_id, turns))
