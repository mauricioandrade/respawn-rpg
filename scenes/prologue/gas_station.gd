class_name GasStation
extends PrologueScene
## Prólogo do Binga: o cliente pede "completa" e a bomba não para nunca.

const FLICKERS: int = 7
const NEXT_SCENE: String = "res://scenes/prologue/god_hall.tscn"

@export var intro: DialogueData
@export var order: DialogueData
@export var start_pump: DialogueData
## O cliente, enquanto o Binga ainda não tentou desligar.
@export var small_talk: DialogueData
@export var cannot_stop: DialogueData
@export var last_words: DialogueData
@export var seconds_until_odd: float = 3.0

## Trocável nos testes, para conferir o fim sem mudar de cena.
var leave: Callable = func() -> void: SceneRouter.go_to_scene(NEXT_SCENE)

@onready var _customer: ExaminePoint = $ExaminePoints/Customer
@onready var _pump: ExaminePoint = $ExaminePoints/Pump
@onready var _meter: FuelMeter = $FuelMeter
@onready var _hose: Node3D = $Props/Hose
@onready var _lamps: Node3D = $Lamps
@onready var _beep: AudioStreamPlayer = $Beep


func _ready() -> void:
	super()
	_play()


func _play() -> void:
	await talk(intro)
	await _customer.used
	await talk(order)
	# Sem comentário, o ponto da bomba passa a ser uma ação.
	_pump.data = null
	_pump.action = "Abastecer"
	await _pump.used
	await talk(start_pump)
	_hose.show()
	_meter.start()
	_customer.used.connect(_on_small_talk)
	_pump.is_active = false
	await wait(seconds_until_odd)
	_pump.action = "Desligar"
	_pump.is_active = true
	await _pump.used
	_customer.used.disconnect(_on_small_talk)
	_pump.is_active = false
	await talk(cannot_stop)
	_meter.go_crazy()
	await _customer.used
	await talk(last_words)
	await _die()


func _on_small_talk() -> void:
	talk(small_talk)


func _die() -> void:
	hero.stop()
	for i: int in FLICKERS:
		_lamps.visible = not _lamps.visible
		await wait(0.16 - 0.015 * i)
	_lamps.show()
	await flash_to(1.0, 0.7)
	_meter.hide()
	_beep.play()
	await _beep.finished
	leave.call()
