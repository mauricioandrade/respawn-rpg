class_name Gym
extends PrologueScene
## Prólogo do Pedro: corrige três alunos com o mesmo conselho, e depois não segue o conselho.

const NEXT_SCENE: String = "res://scenes/prologue/god_hall.tscn"
const FADE_SECONDS: float = 0.5
const DISC_SECONDS: float = 0.3
const NIGHT_LIGHT: float = 0.35

@export var intro: DialogueData
## Um por aluno, na ordem em que estão em Students.
@export var corrections: Array[ChoiceData] = []
@export var closing: DialogueData
@export var discs_lines: Array[DialogueData] = []
@export var last_words: DialogueData

## Trocável nos testes, para conferir o fim sem mudar de cena.
var leave: Callable = func() -> void: SceneRouter.go_to_scene(NEXT_SCENE)

@onready var _points: Node3D = $ExaminePoints
@onready var _bench: ExaminePoint = $ExaminePoints/Bench
@onready var _clock: Sprite3D = $Props/Clock
@onready var _discs: Node3D = $Props/Discs
@onready var _clang: AudioStreamPlayer = $Clang
@onready var _ending: AudioStreamPlayer = $Ending


func _ready() -> void:
	super()
	_flash.color = Color(0.0, 0.0, 0.0, 0.0)
	_play()


func _play() -> void:
	_bench.is_active = false
	var students: Array[ExaminePoint] = []
	for i: int in corrections.size():
		var point: ExaminePoint = _points.get_node("Student%d" % (i + 1))
		point.is_active = false
		students.append(point)
	await talk(intro)
	for i: int in corrections.size():
		await _use(students[i])
		await ask(corrections[i])
	await _close_gym()
	await talk(closing)
	for i: int in discs_lines.size():
		await _use(_bench)
		await _add_disc(_discs.get_child(i))
		await talk(discs_lines[i])
	_bench.action = "Deitar no supino"
	await _use(_bench)
	await talk(last_words)
	await _end()


## Só um lugar por vez pede alguma coisa.
func _use(point: ExaminePoint) -> void:
	point.is_active = true
	await point.used
	point.is_active = false


## A noite cai, todo mundo vai embora e metade das luzes apaga.
func _close_gym() -> void:
	hero.stop()
	await flash_to(1.0, FADE_SECONDS)
	($Students as Node3D).hide()
	($Props/DayLight as Node3D).hide()
	($Props/Lamp1 as Node3D).hide()
	($FrontLight as Light3D).light_energy *= NIGHT_LIGHT
	_clock.frame = _clock.hframes - 1
	for body: CollisionShape3D in $StudentBodies.get_children():
		body.disabled = true
	await wait(FADE_SECONDS)
	await flash_to(0.0, FADE_SECONDS)
	hero.resume()


func _add_disc(pair: Node3D) -> void:
	hero.stop_and_face(_bench.global_position)
	pair.show()
	await create_tween().tween_property(pair, "scale", Vector3.ONE, DISC_SECONDS).from(Vector3(1.6, 1.0, 1.0)).finished
	_clang.play()


## Nada aparece: a tela apaga antes, e só se ouve a barra.
func _end() -> void:
	hero.stop()
	await flash_to(1.0, 0.15)
	_ending.play()
	await _ending.finished
	leave.call()
