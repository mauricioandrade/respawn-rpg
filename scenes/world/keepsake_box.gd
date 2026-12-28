class_name KeepsakeBox
extends Node3D
## Caixa de achados e perdidos: guarda a lembrança da Terra do herói da campanha.

const FOUND_SOUND: AudioStream = preload("res://assets/sons/mundo/aprende.wav")

@export var point: ExaminePoint
@export var after: DialogueData


func _ready() -> void:
	if GameState.progress.is_cleared(GameState.KEEPSAKE_FOUND):
		point.is_active = false
	else:
		point.used.connect(_on_used)


func _on_used() -> void:
	point.is_active = false
	var room := owner as Room
	AudioBus.play(FOUND_SOUND, 0.0, false)
	await room.talk(after)
	GameState.progress.clear(GameState.KEEPSAKE_FOUND)
	# Se ele já leva a de outro herói, a troca fica para a fogueira.
	if GameState.progress.keepsake == null:
		GameState.progress.carry(GameState.own_keepsake())
	GameState.save()
	room.refresh_status()
