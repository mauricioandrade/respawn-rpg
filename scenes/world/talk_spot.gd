class_name TalkSpot
extends Node3D
## Lugar que rende uma conversa inteira toda vez que o herói mexe nele, como um mural.

@export var point: ExaminePoint
@export var dialogue: DialogueData
## Marca no progresso que a conversa já aconteceu. Vazio: não marca nada.
@export var id: StringName
## Passagem que espera por esta conversa.
@export var gate: VictoryGate


func _ready() -> void:
	point.used.connect(_on_used)


func _on_used() -> void:
	await (owner as Room).talk(dialogue)
	if id == &"" or GameState.progress.is_cleared(id):
		return
	GameState.progress.clear(id)
	GameState.save()
	if gate != null:
		gate.refresh()
