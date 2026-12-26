class_name Bedroom
extends PrologueScene
## Prólogo do Daniel: a última partida da noite, com o time que caiu para ele.

const NEXT_SCENE: String = "res://scenes/prologue/god_hall.tscn"
const MATCH_FRAME: int = 1
const DEFEAT_FRAME: int = 2
const FLICKERS: int = 6

@export var intro: DialogueData
@export var match_start: DialogueData
@export var neighbor: DialogueData
@export var window_closed: DialogueData
@export var breathe: DialogueData
@export var last_words: DialogueData
@export var seconds_until_neighbor: float = 3.0

## Trocável nos testes, para conferir o fim sem mudar de cena.
var leave: Callable = func() -> void: SceneRouter.go_to_scene(NEXT_SCENE)

@onready var _computer: ExaminePoint = $ExaminePoints/Computer
@onready var _window: ExaminePoint = $ExaminePoints/Window
@onready var _bed: ExaminePoint = $ExaminePoints/Bed
@onready var _screen: Sprite3D = $Props/Screen
@onready var _view: Sprite3D = $Props/Window
@onready var _screen_light: OmniLight3D = $Props/ScreenLight
@onready var _meter: MatchMeter = $MatchMeter
@onready var _defeat: AudioStreamPlayer = $Defeat


func _ready() -> void:
	super()
	_play()


func _play() -> void:
	_window.is_active = false
	_bed.is_active = false
	await talk(intro)
	await _use(_computer)
	await talk(match_start)
	_screen.frame = MATCH_FRAME
	_meter.start()
	await wait(seconds_until_neighbor)
	await talk(neighbor)
	await _use(_window)
	_view.frame = 1
	_meter.rage_limit = 90.0
	await talk(window_closed)
	await _use(_bed)
	_meter.calm_to(20.0)
	await talk(breathe)
	_meter.rage_limit = 95.0
	_computer.action = "Voltar"
	await _use(_computer)
	await talk(last_words)
	await _die()


## Só um lugar por vez pede alguma coisa.
func _use(point: ExaminePoint) -> void:
	point.is_active = true
	await point.used
	point.is_active = false


## A tela de derrota do jogo dele vira a do nosso.
func _die() -> void:
	hero.stop()
	_meter.rage_limit = MatchMeter.FULL_RAGE
	_meter.rage = MatchMeter.FULL_RAGE
	_screen.frame = DEFEAT_FRAME
	_screen_light.light_color = Color(1.0, 0.25, 0.25)
	await wait(0.8)
	_defeat.play()
	_meter.show_ending("Derrota")
	await wait(1.8)
	for i: int in FLICKERS:
		_meter.show_ending("Você morreu" if i % 2 == 0 else "Derrota")
		await wait(0.16)
	_meter.show_ending("Você morreu")
	await wait(1.6)
	await flash_to(1.0, 0.7)
	leave.call()
