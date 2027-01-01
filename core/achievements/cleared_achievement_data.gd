class_name ClearedAchievementData
extends AchievementData
## Vencer estas lutas, ou abrir estes lugares, com o mesmo herói.

@export var encounters: Array[StringName] = []
## Quantas delas bastam. 0: todas.
@export var needed: int = 0


func is_met(facts: AchievementFacts) -> bool:
	var won: int = encounters.filter(func(encounter: StringName) -> bool: return encounter in facts.cleared).size()
	return won >= (needed if needed > 0 else encounters.size())
