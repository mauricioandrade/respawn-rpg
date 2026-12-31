class_name TreeNodeData
extends Resource
## Um nó da árvore de habilidades: o que ele melhora no herói.

@export var display_name: String
## Só acende para quem sabe esta. Vazio: qualquer um.
@export var needed_skill: SkillData
@export var changes: Array[SkillChange] = []
## Soma na magia máxima.
@export var magic_change: int = 0
