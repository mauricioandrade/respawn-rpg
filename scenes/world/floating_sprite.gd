class_name FloatingSprite
extends Sprite3D
## Enfeite que não para quieto: livro que voa, bola que quica sozinha.

@export var height: float = 0.4
@export var seconds: float = 2.0
## Quica no chão em vez de flutuar.
@export var bounces: bool
@export var frames_per_second: float

var _base: float
var _time: float = 0.0


func _ready() -> void:
	_base = position.y
	# Para dois iguais na mesma sala não se mexerem juntos.
	_time = position.x


func _process(delta: float) -> void:
	_time += delta
	var wave: float = sin(TAU * _time / seconds)
	position.y = _base + height * (absf(wave) if bounces else wave)
	if hframes > 1:
		frame = posmod(int(_time * frames_per_second), hframes)
