class_name EndingAchievementData
extends AchievementData
## Ver finais. O que não for preenchido não importa.

## Este final, com qualquer herói.
@export var ending_id: StringName
## Zerar neste modo.
@export var mode_id: StringName
## Zerar com todos os heróis.
@export var needs_everyone: bool = false


func is_met(facts: AchievementFacts) -> bool:
	if ending_id != &"" and not facts.endings.has_seen(ending_id):
		return false
	if mode_id != &"" and facts.finished_mode != mode_id:
		return false
	return not needs_everyone or facts.endings.has_all(facts.heroes_to_finish)


func progress(facts: AchievementFacts) -> Vector2i:
	if not needs_everyone:
		return Vector2i.ZERO
	return Vector2i(facts.endings.finished_among(facts.heroes_to_finish), facts.heroes_to_finish.size())
