class_name PrintShop
extends PrologueScene
## Prólogo do Anderson: conserta a impressora, e a cada conserto aparece um erro novo.

const NEXT_SCENE: String = "res://scenes/prologue/god_hall.tscn"
const STORM_FRAME: int = 1
const LIGHTNING_SECONDS: float = 0.12
const PAGE_SECONDS: float = 1.5

@export var intro: DialogueData
@export var cartridge_found: DialogueData
## O que ele faz na impressora, na ordem, e o erro que cada conserto revela.
@export var repairs: Array[String] = []
@export var errors: Array[DialogueData] = []
@export var page_out: DialogueData

## Trocável nos testes, para conferir o fim sem mudar de cena.
var leave: Callable = func() -> void: SceneRouter.go_to_scene(NEXT_SCENE)

@onready var _printer: ExaminePoint = $ExaminePoints/Printer
@onready var _shelf: ExaminePoint = $ExaminePoints/Shelf
@onready var _window: Sprite3D = $Props/Window
@onready var _storm: OmniLight3D = $Props/StormLight
@onready var _jam: Node3D = $Props/Jam
@onready var _page: Node3D = $Props/Page
@onready var _beep: AudioStreamPlayer = $Beep
@onready var _printing: AudioStreamPlayer = $Printing
@onready var _thunder: AudioStreamPlayer = $Thunder


func _ready() -> void:
	super()
	_play()


func _play() -> void:
	_printer.is_active = false
	_shelf.is_active = false
	await talk(intro)
	await _use(_shelf)
	await talk(cartridge_found)
	for i: int in repairs.size():
		_printer.action = repairs[i]
		await _use(_printer)
		await _shake()
		_jam.visible = i == 0
		await _lightning()
		_beep.play()
		await talk(errors[i])
	await _print_page()
	await talk(page_out)
	await _end()


## Só um lugar por vez pede alguma coisa.
func _use(point: ExaminePoint) -> void:
	point.is_active = true
	await point.used
	point.is_active = false


func _shake() -> void:
	hero.stop_and_face(_printer.global_position)
	var printer: Node3D = $Props/PrinterFront
	for i: int in 3:
		var tween: Tween = create_tween()
		tween.tween_property(printer, "rotation:z", 0.03, 0.06)
		tween.tween_property(printer, "rotation:z", -0.03, 0.06)
		await tween.finished
	printer.rotation.z = 0.0


## Clarão na janela, cada vez mais perto.
func _lightning() -> void:
	_window.frame = STORM_FRAME
	_storm.show()
	await wait(LIGHTNING_SECONDS)
	_window.frame = 0
	_storm.hide()


func _print_page() -> void:
	hero.stop()
	_printing.play()
	_page.show()
	await create_tween().tween_property(_page, "position", ($PageOut as Node3D).position, PAGE_SECONDS).finished


func _end() -> void:
	hero.stop()
	_window.frame = STORM_FRAME
	_storm.show()
	_thunder.play()
	await flash_to(1.0, 0.05)
	await _thunder.finished
	leave.call()
