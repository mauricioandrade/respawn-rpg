class_name SkillChange
extends Resource
## Um número de uma habilidade que um nó da árvore muda. Vários podem mexer na mesma: somam-se.

@export var skill: SkillData
## O campo que muda. Dentro de outro recurso, com dois pontos: "barrier:damage_multiplier".
@export var property: String
@export var multiplier: float = 1.0
@export var add: float = 0.0
## Troca a descrição, para quando ela cita o número. Vazia: fica a mesma.
@export_multiline var description: String


## Muda a cópia, nunca a habilidade do arquivo.
func apply_to(copy: SkillData) -> void:
	var path: PackedStringArray = property.split(":")
	var owner: Resource = copy
	for i: int in path.size() - 1:
		var inner: Resource = (owner.get(path[i]) as Resource).duplicate()
		owner.set(path[i], inner)
		owner = inner
	var field: String = path[-1]
	var before: Variant = owner.get(field)
	var after: float = before * multiplier + add
	if before is int:
		owner.set(field, roundi(after))
	else:
		owner.set(field, after)
	if description != "":
		copy.description = description
