class_name Flame
extends Sprite3D
## Fogo que tremula, com luz própria.

const FRAMES_PER_SECOND: float = 11.0
const FLICKER: float = 0.12

@export var energy: float = 5.0

var _time: float = 0.0

@onready var _light: OmniLight3D = $Light


func _ready() -> void:
	# Duas chamas lado a lado não ficam iguais.
	_time = global_position.x * 1.3


func _process(delta: float) -> void:
	_time += delta
	frame = int(absf(_time) * FRAMES_PER_SECOND) % hframes
	_light.light_energy = energy * scale.y * (1.0 - FLICKER + FLICKER * sin(_time * 11.0) * sin(_time * 6.1))
