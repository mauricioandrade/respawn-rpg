class_name FuelMeter
extends PixelCanvas
## Visor da bomba. Depois de ligado, só sobe.

@export var price_per_liter: float = 5.89
@export var liters_per_second: float = 14.0
## Quanto a vazão cresce por segundo.
@export var growth: float = 1.35
@export var crazy_growth: float = 2.6
@export var max_liters: float = 99999.0

var liters: float = 0.0
var is_running: bool = false

@onready var _liters: Label = $Panel/Liters
@onready var _total: Label = $Panel/Total


func start() -> void:
	is_running = true
	show()


func go_crazy() -> void:
	growth = crazy_growth


func _process(delta: float) -> void:
	if not is_running:
		return
	liters = minf(liters + liters_per_second * delta, max_liters)
	liters_per_second *= pow(growth, delta)
	_liters.text = _with_comma(liters)
	_total.text = _with_comma(liters * price_per_liter)


func _with_comma(value: float) -> String:
	return ("%.2f" % value).replace(".", ",")
