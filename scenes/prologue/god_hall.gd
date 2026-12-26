class_name GodHall
extends PrologueScene
## Salão do Deus: ele anuncia a classe e a regra, e despacha o herói para a região 1.

@export var arrival: DialogueData
@export var verdict: DialogueData
@export var rule: DialogueData

## Trocável nos testes, para conferir o fim sem mudar de cena.
var leave: Callable = func() -> void:
	SceneRouter.go_to_room(
		GameState.room_path(GameState.FIRST_ROOM), GameState.FIRST_SPAWN, Facing.Direction.DOWN
	)

@onready var _god: ExaminePoint = $ExaminePoints/God
@onready var _beam: OmniLight3D = $Beam


func _ready() -> void:
	super()
	_play()


func _play() -> void:
	await talk(arrival)
	await _god.used
	_god.is_active = false
	await talk(verdict)
	await _change_class()
	await talk(rule)
	hero.stop()
	await flash_to(1.0, 0.8)
	leave.call()


## Um clarão troca a roupa da Terra pela da classe.
func _change_class() -> void:
	hero.stop()
	_beam.light_color = GameState.hero_or_default().accent_light
	_beam.global_position = hero.global_position + Vector3(0.0, 2.0, 1.2)
	await create_tween().tween_property(_beam, "light_energy", 12.0, 0.5).finished
	await flash_to(1.0, 0.15)
	hero.dress(false)
	hero.facing = Facing.Direction.DOWN
	await flash_to(0.0, 0.5)
	await create_tween().tween_property(_beam, "light_energy", 0.0, 0.6).finished
