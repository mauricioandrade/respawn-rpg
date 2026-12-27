class_name SkillShrine
extends Node3D
## Lugar escondido onde o herói descobre uma habilidade nova.

const LEARN_SOUND: AudioStream = preload("res://assets/sons/mundo/aprende.wav")

@export var id: StringName
## Vazio quando cada herói aprende uma coisa diferente aqui.
@export var skill: SkillData
## Para salas divididas por mais de um herói. Chave: id do herói.
@export var hero_skills: Dictionary[StringName, SkillData] = {}
@export var point: ExaminePoint
@export var lesson: DialogueData


func _ready() -> void:
	if GameState.progress.is_cleared(id):
		point.is_active = false
	else:
		point.used.connect(_on_used)


func _on_used() -> void:
	point.is_active = false
	AudioBus.play(LEARN_SOUND, 0.0, false)
	await (owner as Room).talk(lesson)
	GameState.progress.learn(hero_skills.get(GameState.hero_or_default().id, skill))
	GameState.progress.clear(id)
	GameState.save()
