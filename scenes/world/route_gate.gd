class_name RouteGate
extends Node3D
## Passagem que só abre para quem tem a habilidade de mapa certa. Aberta, continua aberta.
## Cada tipo de passagem estende esta classe e anima do seu jeito.

@export var id: StringName
## Precisa ser igual a map_ability do herói.
@export var ability: StringName
## Verbo no aviso, para quem consegue abrir. Os outros só examinam.
@export var action: String
@export var point: ExaminePoint
@export var exit: RoomExit
## Comentário do herói depois de abrir.
@export var after: DialogueData


func _ready() -> void:
	exit.monitoring = false
	if GameState.progress.is_cleared(id):
		_open()
		_show_open()
	elif GameState.hero_or_default().map_ability == ability:
		point.data = null
		point.action = action
		point.used.connect(_on_used)


## Animação de abrir. Quem estende usa await até o fim.
func _play_opening() -> void:
	pass


## Já aberta ao entrar na sala, sem animação.
func _show_open() -> void:
	pass


func _on_used() -> void:
	var room := owner as Room
	point.is_active = false
	room.hero.stop()
	await _play_opening()
	_open()
	GameState.progress.clear(id)
	GameState.save()
	if after != null:
		await room.talk(after)
	room.hero.resume()


func _open() -> void:
	point.is_active = false
	exit.monitoring = true
	($Closed/Shape as CollisionShape3D).set_deferred("disabled", true)
