class_name SkillChange
extends Resource
## Um número que um nó da árvore muda, de uma habilidade ou da ficha. Vários podem mexer no mesmo: somam-se.

## Vazia nas mudanças da ficha.
@export var skill: SkillData
## O campo que muda. Dentro de outro recurso, com dois pontos: "barrier:damage_multiplier". Vazio: só a descrição muda.
@export var property: String
@export var multiplier: float = 1.0
@export var add: float = 0.0
## Põe este recurso no lugar do que o campo tinha. Com ele, os números acima não valem.
@export var replacement: Resource
## Troca a descrição, para quando ela cita o número. Vazia: fica a mesma.
@export_multiline var description: String


## Muda a cópia, nunca o recurso do arquivo.
func apply_to(copy: Resource) -> void:
	if description != "":
		(copy as SkillData).description = description
	if property == "":
		return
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
