class_name SkillChange
extends Resource
## Um número de uma habilidade que um nó da árvore muda. Vários podem mexer na mesma: somam-se.

@export var skill: SkillData
## O campo que muda. Dentro de outro recurso, com dois pontos: "barrier:damage_multiplier".
@export var property: String
@export var multiplier: float = 1.0
@export var add: float = 0.0
## Põe este recurso no lugar do que o campo tinha. Com ele, os números acima não valem.
@export var replacement: Resource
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
	if replacement != null:
		owner.set(field, replacement)
	else:
		var after: float = owner.get(field) * multiplier + add
		owner.set(field, roundi(after) if owner.get(field) is int else after)
	if description != "":
		copy.description = description
