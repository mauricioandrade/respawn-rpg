class_name Stockroom
extends PrologueScene
## Prólogo do Serginho: a pilha de refrigerante perfeita, menos por uma latinha torta.

const NEXT_SCENE: String = "res://scenes/prologue/god_hall.tscn"
const CARRY_HEIGHT := Vector3(0.0, 3.5, 0.1)
const FALL_SECONDS: float = 0.9

@export var intro: DialogueData
@export var half_done: DialogueData
@export var closing_time: DialogueData
@export var crooked_can: DialogueData

## Trocável nos testes, para conferir o fim sem mudar de cena.
var leave: Callable = func() -> void: SceneRouter.go_to_scene(NEXT_SCENE)

@onready var _pallet: ExaminePoint = $ExaminePoints/Pallet
@onready var _pile_point: ExaminePoint = $ExaminePoints/Pile
@onready var _pile: Node3D = $Pile
@onready var _carried: Node3D = $Props/Carried
@onready var _can: Node3D = $Pile/CrookedCan
@onready var _crash: AudioStreamPlayer = $Crash
@onready var _rolling: AudioStreamPlayer = $Rolling


func _ready() -> void:
	super()
	_flash.color = Color(0.0, 0.0, 0.0, 0.0)
	_carried.reparent(hero)
	_carried.position = CARRY_HEIGHT
	_play()


func _play() -> void:
	_pile_point.is_active = false
	await talk(intro)
	await _stack($Pile/Layer3 as Node3D)
	await talk(half_done)
	await _stack($Pile/Layer4 as Node3D)
	await talk(closing_time)
	_can.show()
	await talk(crooked_can)
	_pile_point.action = "Arrumar"
	await _use(_pile_point)
	await _fall()


func _stack(layer: Node3D) -> void:
	await _use(_pallet)
	_carried.show()
	await _use(_pile_point)
	_carried.hide()
	layer.show()


## Só um lugar por vez pede alguma coisa.
func _use(point: ExaminePoint) -> void:
	point.is_active = true
	await point.used
	point.is_active = false


## A tela escurece antes de a pilha chegar nele. O resto é só barulho.
func _fall() -> void:
	hero.stop()
	await create_tween().tween_property(_can, "position:z", 0.6, 0.4).as_relative().finished
	await wait(0.5)
	var wobble: Tween = create_tween()
	for angle: float in [0.03, -0.04, 0.05]:
		wobble.tween_property(_pile, "rotation:z", angle, 0.22)
	await wobble.finished
	_crash.play()
	create_tween().set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD).tween_property(
		_pile, "rotation:x", 0.7, FALL_SECONDS
	)
	await flash_to(1.0, FALL_SECONDS * 0.6)
	if _crash.playing:
		await _crash.finished
	_rolling.play()
	await _rolling.finished
	leave.call()
