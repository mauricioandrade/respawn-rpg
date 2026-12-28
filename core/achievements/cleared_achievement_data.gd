class_name ClearedAchievementData
extends AchievementData
## Vencer todas estas lutas do mapa com o mesmo herói.

@export var encounters: Array[StringName] = []


func is_met(facts: AchievementFacts) -> bool:
	return encounters.all(func(encounter: StringName) -> bool: return encounter in facts.cleared)
