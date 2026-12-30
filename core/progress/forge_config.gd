class_name ForgeConfig
extends Resource
## Materiais e custos da forja. Os valores ficam em data/forge/forja.tres.

@export var materials: Array[MaterialData] = []
## Uma por nível da arma, em ordem.
@export var steps: Array[ForgeStepData] = []
@export var relics_to_temper: int
@export var relics_to_switch: int


## O que esta luta deixa. Vazio: nada.
func dropped_by(encounter_id: StringName) -> Array[MaterialData]:
	return materials.filter(func(material: MaterialData) -> bool: return encounter_id in material.sources)
