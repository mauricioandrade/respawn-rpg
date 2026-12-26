class_name SkillShrine
extends Node3D
## Lugar escondido onde o herói descobre uma habilidade nova.

@export var id: StringName
@export var skill: SkillData
@export var point: ExaminePoint
@export var lesson: DialogueData


func _ready() -> void:
	if GameState.progress.is_cleared(id):
		point.is_active = false
	else:
		point.used.connect(_on_used)


func _on_used() -> void:
	point.is_active = false
	await (owner as Room).talk(lesson)
	GameState.progress.learn(skill)
	GameState.progress.clear(id)
	GameState.save()
