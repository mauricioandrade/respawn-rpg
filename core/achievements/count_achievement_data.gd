class_name CountAchievementData
extends AchievementData
## Fazer a mesma coisa várias vezes, somando todas as campanhas.

@export var key: StringName
@export var goal: int = 1


func is_met(facts: AchievementFacts) -> bool:
	return facts.record.count(key) >= goal


func progress(facts: AchievementFacts) -> Vector2i:
	if goal <= 1:
		return Vector2i.ZERO
	return Vector2i(mini(facts.record.count(key), goal), goal)
