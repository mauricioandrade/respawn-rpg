class_name Classroom
extends PrologueScene
## Prólogo do Dodo: ninguém presta atenção na aula, até ele subir na cadeira.

const NEXT_SCENE: String = "res://scenes/prologue/god_hall.tscn"
const ATTENTIVE_FRAME: int = 2
const CHAIR_HEIGHT: float = 1.15
const FALL_SECONDS: float = 0.45

@export var intro: DialogueData
@export var first_sentence: DialogueData
@export var ask_class: DialogueData
@export var second_sentence: DialogueData
@export var fetch_chair: DialogueData
@export var question: DialogueData
@export var last_words: DialogueData

## Trocável nos testes, para conferir o fim sem mudar de cena.
var leave: Callable = func() -> void: SceneRouter.go_to_scene(NEXT_SCENE)

@onready var _board: ExaminePoint = $ExaminePoints/Board
@onready var _class: ExaminePoint = $ExaminePoints/Class
@onready var _chair_point: ExaminePoint = $ExaminePoints/Chair
@onready var _writing: Sprite3D = $Props/Board
@onready var _chair: Node3D = $Props/Chair
@onready var _chair_shape: CollisionShape3D = $Props/Chair/Body/Shape
@onready var _under_board: Marker3D = $Props/UnderBoard
@onready var _students: Node3D = $Students
@onready var _crash: AudioStreamPlayer = $Crash


func _ready() -> void:
	super()
	_play()


func _play() -> void:
	_chair_point.is_active = false
	await talk(intro)
	await _write(first_sentence)
	var comment: ExamineData = _class.data
	_class.data = null
	_class.action = "Perguntar"
	await _class.used
	await talk(ask_class)
	_class.data = comment
	_class.action = "Examinar"
	await _write(second_sentence)
	_board.is_active = false
	_chair_point.is_active = true
	await _chair_point.used
	_chair_point.is_active = false
	await _bring_chair()
	await talk(fetch_chair)
	_board.action = "Subir"
	_board.is_active = true
	await _board.used
	_board.is_active = false
	await _climb()
	_writing.frame += 1
	await talk(question)
	for student: Npc in _students.get_children():
		student.sequence = [ATTENTIVE_FRAME]
	hero.facing = Facing.Direction.LEFT
	await talk(last_words)
	await _fall()


func _write(comment: DialogueData) -> void:
	await _board.used
	_writing.frame += 1
	await talk(comment)


func _bring_chair() -> void:
	hero.stop()
	_chair_shape.disabled = true
	await create_tween().tween_property(_chair, "global_position", _under_board.global_position, 0.6).finished


func _climb() -> void:
	hero.stop()
	var top: Vector3 = _under_board.global_position + Vector3(0.0, CHAIR_HEIGHT, 0.15)
	hero.facing = Facing.Direction.UP
	await create_tween().tween_property(hero, "global_position", top, 0.35).finished


## A tela clareia antes do chão.
func _fall() -> void:
	hero.stop()
	_crash.play()
	var wobble: Tween = create_tween()
	for angle: float in [0.09, -0.12, 0.14]:
		wobble.tween_property(_chair, "rotation:z", angle, 0.13)
	await wobble.finished
	var tween: Tween = create_tween().set_parallel().set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
	tween.tween_property(_chair, "rotation:z", 1.2, FALL_SECONDS)
	tween.tween_property(hero, "global_position", _under_board.global_position + Vector3(-1.6, 0.2, 0.6), FALL_SECONDS)
	await flash_to(1.0, FALL_SECONDS)
	if _crash.playing:
		await _crash.finished
	leave.call()
