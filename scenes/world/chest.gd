class_name Chest
extends StaticBody3D
## Baú: abre uma vez só e entrega moedas.

const OPEN_ANGLE: float = -1.9
const OPEN_SOUND: AudioStream = preload("res://assets/sons/mundo/bau.wav")
const OPEN_SECONDS: float = 0.35

@export var id: StringName
@export var coins: int
@export var point: ExaminePoint
@export var after: DialogueData

@export_group("Vigia")
## Encontro que precisa ser vencido antes de abrir. Vazio: abre sempre.
@export var guard_id: StringName
## O que o herói comenta enquanto o baú está vigiado.
@export var guarded: ExamineData

@onready var _lid: Node3D = $Lid


func _ready() -> void:
	if GameState.progress.is_cleared(id):
		_lid.rotation.x = OPEN_ANGLE
		point.is_active = false
	elif guard_id != &"" and not GameState.progress.is_cleared(guard_id):
		point.data = guarded
		point.action = "Examinar"
	else:
		point.used.connect(_on_used)


func _on_used() -> void:
	var room := owner as Room
	point.is_active = false
	GameState.progress.coins += coins
	GameState.progress.clear(id)
	GameState.save()
	room.refresh_status()
	room.hero.stop()
	AudioBus.play(OPEN_SOUND)
	await create_tween().tween_property(_lid, "rotation:x", OPEN_ANGLE, OPEN_SECONDS).finished
	room.talk(after)
