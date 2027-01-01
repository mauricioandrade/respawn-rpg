class_name Tumbleweed
extends Sprite3D
## Mato seco que o vento empurra de um lado a outro, atrás de onde o herói anda.

const SPEED: float = 3.6
const HOP: float = 0.45
const HOPS_PER_UNIT: float = 0.9
const WAIT := Vector2(5.0, 14.0)

## Até onde ele vai para cada lado antes de sumir.
@export var reach: float = 24.0

var _wait: float = 0.0

@onready var _radius: float = texture.get_height() * pixel_size * 0.5


func _ready() -> void:
	position.x = randf_range(-reach, 0.0)


func _process(delta: float) -> void:
	if _wait > 0.0:
		_wait -= delta
		return
	position.x += SPEED * delta
	position.y = _radius + absf(sin(position.x * HOPS_PER_UNIT)) * HOP
	rotation.z = -position.x / _radius
	if position.x > reach:
		position.x = -reach
		_wait = randf_range(WAIT.x, WAIT.y)
