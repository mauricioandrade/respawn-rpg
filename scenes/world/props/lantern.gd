extends Node3D
## Faz a luz da lanterna tremular de leve.

const STRENGTH: float = 0.1

var _energy: float
var _time: float

@onready var _light: OmniLight3D = $Light


func _ready() -> void:
	_energy = _light.light_energy
	# Cada lanterna começa em um ponto diferente do ciclo.
	_time = global_position.x * 1.7 + global_position.z


func _process(delta: float) -> void:
	_time += delta
	_light.light_energy = _energy * (1.0 - STRENGTH + STRENGTH * sin(_time * 9.0) * sin(_time * 5.3))
