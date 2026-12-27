class_name SawMeter
extends PixelCanvas
## Ritmo da serra: o traço vai e volta, e apertar com ele no meio corta mais fundo.

signal stroked
signal finished

const FULL: float = 100.0

@export var swings_per_second: float = 0.55
## Metade da largura do meio, de 0 a 1.
@export var good_zone: float = 0.3
@export var good_cut: float = 34.0
@export var bad_cut: float = 14.0

var is_running: bool = false
var cut: float = 0.0

var _clock: float = 0.0

@onready var _marker: ColorRect = $Panel/Rhythm/Marker
@onready var _marker_middle: float = _marker.position.x
@onready var _swing: float = ($Panel/Rhythm as ColorRect).size.x / 2.0 - 3.0
@onready var _bar: ColorRect = $Panel/CutBack/Cut
@onready var _bar_width: float = ($Panel/CutBack as ColorRect).size.x - 2.0


## Use com await: volta quando a tora terminar.
func run() -> void:
	cut = 0.0
	_clock = 0.0
	_show_cut()
	is_running = true
	show()
	await finished
	hide()


func _process(delta: float) -> void:
	if is_running:
		_clock += delta
		_marker.position.x = roundf(_marker_middle + _place() * _swing)


func _unhandled_input(event: InputEvent) -> void:
	if not is_running or event.is_echo():
		return
	if event.is_action_pressed("interact") or event.is_action_pressed("ui_accept"):
		get_viewport().set_input_as_handled()
		_stroke()


## De -1 a 1, com o meio do ritmo em zero.
func _place() -> float:
	return sin(_clock * TAU * swings_per_second + PI / 2.0)


func _stroke() -> void:
	cut = minf(cut + (good_cut if absf(_place()) <= good_zone else bad_cut), FULL)
	_show_cut()
	stroked.emit()
	if cut >= FULL:
		is_running = false
		finished.emit()


func _show_cut() -> void:
	_bar.size.x = roundf(_bar_width * cut / FULL)
