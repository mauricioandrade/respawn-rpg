class_name StudyDesk
extends PrologueScene
## Prólogo do Mauricio: questões de concurso cada vez piores, e a noite que não acaba.

const NEXT_SCENE: String = "res://scenes/prologue/god_hall.tscn"
const FADE_SECONDS: float = 0.35
const FLICKERS: int = 5

@export var intro: DialogueData
@export var sleepy: DialogueData
@export var coffee: DialogueData
## Cada questão respondida adianta o relógio e aumenta a pilha de apostilas.
@export var questions: Array[ChoiceData] = []
@export var last_question: ChoiceData

## Trocável nos testes, para conferir o fim sem mudar de cena.
var leave: Callable = func() -> void: SceneRouter.go_to_scene(NEXT_SCENE)

@onready var _desk: ExaminePoint = $ExaminePoints/Desk
@onready var _coffee_point: ExaminePoint = $ExaminePoints/Coffee
@onready var _clock: Sprite3D = $Props/Clock
@onready var _piles: Node3D = $Piles
@onready var _lamp: OmniLight3D = $Props/LampLight
@onready var _book: AudioStreamPlayer = $Book
@onready var _alarm: AudioStreamPlayer = $Alarm


func _ready() -> void:
	super()
	_flash.color = Color(0.0, 0.0, 0.0, 0.0)
	_play()


func _play() -> void:
	_desk.is_active = false
	_coffee_point.is_active = false
	await talk(intro)
	for i: int in questions.size():
		await _use(_desk)
		await ask(questions[i])
		await _pass_hours(i)
		_desk.action = "Só mais uma"
		if i == questions.size() - 2:
			await talk(sleepy)
			await _use(_coffee_point)
			await talk(coffee)
	await _use(_desk)
	await ask(last_question)
	await _black_out()


## Só um lugar por vez pede alguma coisa.
func _use(point: ExaminePoint) -> void:
	point.is_active = true
	await point.used
	point.is_active = false


func _pass_hours(index: int) -> void:
	hero.stop()
	await flash_to(1.0, FADE_SECONDS)
	_clock.frame = index + 1
	_piles.get_child(index).show()
	_book.play()
	await wait(FADE_SECONDS)
	await flash_to(0.0, FADE_SECONDS)
	hero.resume()


## A luz falha, a tela apaga e o despertador toca para ninguém.
func _black_out() -> void:
	hero.stop()
	for i: int in FLICKERS:
		_lamp.visible = not _lamp.visible
		await wait(0.12)
	await flash_to(1.0, 0.8)
	await wait(0.8)
	_alarm.play()
	await _alarm.finished
	leave.call()
