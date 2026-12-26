class_name Campfire
extends StaticBody3D
## Fogueira: recupera, salva e vira o lugar para onde o herói volta quando perde.

@export var point: ExaminePoint
@export var after: DialogueData


func _ready() -> void:
	# Chegar já basta para voltar aqui; descansar é outra coisa.
	GameState.progress.camp = StringName(owner.scene_file_path.get_file().get_basename())
	point.used.connect(_on_used)


func _on_used() -> void:
	var room := owner as Room
	GameState.progress.recover(GameState.camp_heal_ratio())
	GameState.save()
	room.refresh_status()
	room.talk(after)
