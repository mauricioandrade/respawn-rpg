class_name EndingScene
extends Node3D
## Mostra o final escolhido em GameState.ending: monta o cenário, toca a conversa e fecha com o cartão de fim.

const MUSIC: AudioStream = preload("res://assets/musica/titulo.ogg")
const TITLE: String = "res://scenes/ui/title.tscn"
const ENDING: String = "res://scenes/endings/ending.tscn"
const FLASH_SECONDS: float = 0.8
const BREATH_SECONDS: float = 1.2
## O que a cena emprestada tem e um final não usa.
const UNUSED: Array[String] = ["Encounters"]

## Trocável nos testes, para conferir o fim sem mudar de cena.
var leave: Callable = SceneRouter.go_to_scene

var _stage: Node3D

@onready var _dialogue_ui: DialogueUI = $DialogueUI
@onready var _flash: ColorRect = $Flash/White
@onready var _card: EndingCard = $EndingCard


func _ready() -> void:
	AudioBus.play_music(MUSIC)
	_play()


func _play() -> void:
	var ending: EndingData = GameState.ending
	var part: EndingData = ending
	while part != null:
		_set_stage(part)
		await _flash_to(0.0)
		await _wait(BREATH_SECONDS)
		_dialogue_ui.in_earth_clothes = part.wears_earth_clothes
		await _dialogue_ui.play(part.dialogue)
		await _wait(BREATH_SECONDS)
		part = part.next
		if part != null:
			await _flash_to(1.0)
	var record: EndingRecord = GameState.record_ending()
	var opens_true: bool = record.has_all(GameState.CONFIG.heroes_to_finish) and not record.saw_true_ending
	await _card.present(ending, record.finished_among(GameState.CONFIG.heroes_to_finish), GameState.CONFIG.heroes_to_finish.size())
	if opens_true:
		GameState.choose_true_ending()
	leave.call(ENDING if opens_true else TITLE)


## A cena emprestada entra sem o roteiro, sem as telas e sem os inimigos dela.
func _set_stage(part: EndingData) -> void:
	if _stage != null:
		_stage.queue_free()
		_stage = null
	var stage: Node3D = (load(part.stage) as PackedScene).instantiate()
	stage.set_script(null)
	for child: Node in stage.get_children():
		if child is CanvasLayer or child.name in UNUSED:
			child.free()
	add_child(stage)
	_stage = stage
	var hero: Hero = stage.get_node("Hero")
	hero.stop()
	hero.dress(part.wears_earth_clothes)
	hero.facing = part.facing
	hero.visible = part.shows_hero
	hero.global_position = part.hero_position
	hero.reset_physics_interpolation()
	(stage.get_node("RoomCamera") as RoomCamera).snap_to_target()
	for path: String in part.prop_frames:
		(stage.get_node(path) as Sprite3D).frame = part.prop_frames[path]
	for figure: EndingFigure in part.figures:
		var view := EndingFigureView.new()
		view.setup(figure)
		stage.add_child(view)


func _flash_to(alpha: float) -> void:
	var tween: Tween = create_tween()
	tween.tween_property(_flash, "color:a", alpha, FLASH_SECONDS)
	await tween.finished


func _wait(seconds: float) -> void:
	await create_tween().tween_interval(seconds).finished
