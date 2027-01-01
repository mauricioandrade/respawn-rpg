class_name BattleLesson
extends Resource
## Uma lição de luta. O id fica marcado no progresso, para não repetir.

@export var id: StringName
@export var dialogue: DialogueData
## Explica o No Ponto: só para quem joga com ele ligado.
@export var is_about_press: bool = false
