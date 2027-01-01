class_name Bestiary
extends Resource
## Todas as páginas do livro de criaturas, na ordem em que a tela mostra.

@export var pages: Array[BestiaryPageData] = []
## Lutas que todo herói venceu para ver um final.
@export var finished_encounters: Array[StringName] = []


## Põe no livro as lutas que uma campanha guarda como vencidas.
## Devolve true se entrou alguma criatura nova.
func fill_from(record: BestiaryRecord, hero_id: StringName, cleared: Array[StringName]) -> bool:
	var has_new: bool = false
	for page: BestiaryPageData in pages:
		var enemy: StringName = page.enemy_for(hero_id)
		if enemy == &"" or record.has_defeated(enemy):
			continue
		if page.encounters.any(func(id: StringName) -> bool: return id in cleared):
			record.defeat(enemy)
			has_new = true
	return has_new


func defeated_count(record: BestiaryRecord) -> int:
	return pages.filter(func(page: BestiaryPageData) -> bool: return record.last_defeated(page.enemies()) != &"").size()
