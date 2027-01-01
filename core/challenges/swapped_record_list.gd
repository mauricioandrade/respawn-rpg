class_name SwappedRecordList
extends Resource
## As nove Fichas Trocadas, na ordem em que a mesa mostra.

@export var items: Array[SwappedRecordData] = []


## As oito que este herói pode abrir: a dele fica de fora.
func open_to(hero_id: StringName) -> Array[SwappedRecordData]:
	return items.filter(func(record: SwappedRecordData) -> bool: return record.has_match(hero_id))


## Os generais que uma campanha guarda como vencidos nestas lutas.
func beaten_in(cleared: Array[StringName]) -> Array[StringName]:
	var enemies: Array[StringName] = []
	for record: SwappedRecordData in items:
		if record.id in cleared:
			enemies.append(record.enemy.id)
	return enemies
