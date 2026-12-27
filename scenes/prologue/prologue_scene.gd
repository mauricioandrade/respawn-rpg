class_name PrologueScene
extends Node3D
## Base das cenas de abertura: o herói com a roupa da Terra, conversas e o clarão branco.

## A abertura não tem música: a do título se despede aqui.
const MUSIC_FADE: float = 1.5

@export var hero: Hero
@export var camera: RoomCamera

@onready var _dialogue_ui: DialogueUI = $DialogueUI
@onready var _flash: ColorRect = $Flash/White


func _ready() -> void:
	AudioBus.stop_music(MUSIC_FADE)
	var points: Array[ExaminePoint] = []
	points.assign($ExaminePoints.get_children())
	($ExamineUI as ExamineUI).setup(hero, camera, points)


## Use com await. O herói fica parado até o fim da conversa.
func talk(dialogue: DialogueData) -> void:
	hero.stop()
	_dialogue_ui.in_earth_clothes = hero.wears_earth_clothes
	await _dialogue_ui.play(dialogue)
	hero.resume()


## Pergunta ao jogador e toca a conversa da resposta.
func ask(choice: ChoiceData) -> void:
	hero.stop()
	var option: ChoiceOption = await ($ChoiceUI as ChoiceUI).ask(choice)
	await talk(option.reply)


func flash_to(alpha: float, seconds: float) -> void:
	var tween: Tween = create_tween()
	tween.tween_property(_flash, "color:a", alpha, seconds)
	await tween.finished


## Espera que respeita a pausa e acaba junto com a cena.
func wait(seconds: float) -> void:
	await create_tween().tween_interval(seconds).finished
