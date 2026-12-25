class_name ExamineData
extends Resource
## O que cada herói comenta ao examinar um ponto do mapa. Um .tres por ponto em data/examine/.

## Chave: id do herói.
@export var lines: Dictionary[StringName, String] = {}


func line_for(hero_id: StringName) -> String:
	return lines.get(hero_id, "")
