class_name BackAlley
extends PrologueScene
## Prólogo do Gustavo: escondido dos cobradores, ele joga uma pedra para distrair e erra.

const NEXT_SCENE: String = "res://scenes/prologue/god_hall.tscn"
const WALK_SECONDS: float = 1.8
const STONE_SPEED: float = 17.0
const HAND_HEIGHT := Vector3(0.6, 2.2, 0.0)

@export var intro: DialogueData
@export var collectors_arrive: DialogueData
@export var stone_found: DialogueData
@export var missed: DialogueData
@export var last_words: DialogueData

## Trocável nos testes, para conferir o fim sem mudar de cena.
var leave: Callable = func() -> void: SceneRouter.go_to_scene(NEXT_SCENE)

@onready var _hide: ExaminePoint = $ExaminePoints/Hide
@onready var _stone_point: ExaminePoint = $ExaminePoints/Stone
@onready var _throw: ExaminePoint = $ExaminePoints/Throw
@onready var _hideout: Marker3D = $Props/HidingPlace
@onready var _hideout_walls: StaticBody3D = $HideoutWalls
@onready var _collectors: Node3D = $Collectors
@onready var _stone: Node3D = $Props/Stone
@onready var _bounces: Node3D = $StoneBounces
@onready var _ping: AudioStreamPlayer = $Ping


func _ready() -> void:
	super()
	_flash.color = Color(0.0, 0.0, 0.0, 0.0)
	_play()


func _play() -> void:
	_stone_point.is_active = false
	_throw.is_active = false
	await talk(intro)
	await _use(_hide)
	await _hide_behind()
	await _walk_collectors($CollectorsStop as Node3D)
	await talk(collectors_arrive)
	await _use(_stone_point)
	_stone.hide()
	await talk(stone_found)
	await _use(_throw)
	await _throw_stone()
	await talk(missed)
	await _get_caught()


## Só um lugar por vez pede alguma coisa.
func _use(point: ExaminePoint) -> void:
	point.is_active = true
	await point.used
	point.is_active = false


func _hide_behind() -> void:
	hero.stop()
	await create_tween().tween_property(hero, "global_position", _hideout.global_position, 0.6).finished
	for shape: CollisionShape3D in _hideout_walls.get_children():
		shape.disabled = false
	hero.facing = Facing.Direction.RIGHT


func _walk_collectors(place: Node3D) -> void:
	hero.stop()
	await create_tween().tween_property(_collectors, "global_position", place.global_position, WALK_SECONDS).finished


## A pedra bate em tudo, menos no latão, e para em cima do esconderijo.
func _throw_stone() -> void:
	hero.stop()
	hero.facing = Facing.Direction.RIGHT
	_stone.global_position = hero.global_position + HAND_HEIGHT
	_stone.show()
	for bounce: Node3D in _bounces.get_children():
		var seconds: float = _stone.global_position.distance_to(bounce.global_position) / STONE_SPEED
		await create_tween().tween_property(_stone, "global_position", bounce.global_position, seconds).finished
		_ping.play()
	await wait(0.7)


## Sem violência: a tela escurece antes de eles chegarem.
func _get_caught() -> void:
	hero.stop()
	_walk_collectors($CollectorsClose as Node3D)
	await flash_to(1.0, WALK_SECONDS)
	await wait(0.5)
	await talk(last_words)
	hero.stop()
	leave.call()
