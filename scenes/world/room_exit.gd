class_name RoomExit
extends Area3D
## Saída na borda da sala: leva o herói ao ponto de chegada de outra sala.

const SOUND: AudioStream = preload("res://assets/sons/mundo/passagem.wav")

## Vazio: a sala em que a campanha do herói começa.
@export_file("*.tscn") var target_room: String
@export var target_spawn: StringName
## Quem não deixa passar. Tentar sair começa a luta com ele.
@export var guard: Encounter


func _ready() -> void:
	body_entered.connect(_on_body_entered)


func _on_body_entered(body: Node3D) -> void:
	var hero := body as Hero
	if hero == null:
		return
	if is_instance_valid(guard) and not guard.is_queued_for_deletion():
		guard.fight(hero, self)
	else:
		AudioBus.play(SOUND)
		SceneRouter.go_to_room(destination(), target_spawn, hero.facing)


func destination() -> String:
	return target_room if target_room != "" else GameState.first_room_path()
