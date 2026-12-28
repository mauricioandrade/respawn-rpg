class_name AchievementList
extends Resource
## Todas as conquistas do jogo, na ordem em que a tela mostra.

@export var items: Array[AchievementData] = []


## Marca no registro as que acabaram de ser cumpridas e devolve quais foram.
func unlock_met(facts: AchievementFacts) -> Array[AchievementData]:
	var earned: Array[AchievementData] = []
	for item: AchievementData in items:
		if not facts.record.has(item.id) and item.is_met(facts):
			facts.record.unlock(item.id)
			earned.append(item)
	return earned


func unlocked_count(record: AchievementRecord) -> int:
	return items.filter(func(item: AchievementData) -> bool: return record.has(item.id)).size()
