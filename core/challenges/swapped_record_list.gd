class_name SwappedRecordList
extends Resource
## As nove Fichas Trocadas, na ordem em que a mesa mostra.

@export var items: Array[SwappedRecordData] = []


## As oito que este herói pode abrir: a dele fica de fora.
func open_to(hero_id: StringName) -> Array[SwappedRecordData]:
	return items.filter(func(record: SwappedRecordData) -> bool: return record.has_match(hero_id))
