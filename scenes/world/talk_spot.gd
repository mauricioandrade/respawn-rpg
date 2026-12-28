class_name TalkSpot
extends Node3D
## Lugar que rende uma conversa inteira toda vez que o herói mexe nele, como um mural.

@export var point: ExaminePoint
@export var dialogue: DialogueData


func _ready() -> void:
	point.used.connect(_on_used)


func _on_used() -> void:
	(owner as Room).talk(dialogue)
