class_name Hero
extends CharacterBody3D
## Herói no mapa: lê a entrada, anda no plano e troca o quadro da folha 4x4.

const COLUMNS: int = 4
const MIN_STEP: float = 0.004

@export var walk: WalkConfig
@export var wears_earth_clothes: bool = false

var facing: Facing.Direction = Facing.Direction.DOWN:
	set(value):
		facing = value
		if is_node_ready():
			_show_frame()

var _walk_time: float = 0.0

@onready var _sprite: Sprite3D = $Sprite3D


func _ready() -> void:
	dress(wears_earth_clothes)
	_show_frame()


func _physics_process(delta: float) -> void:
	var movement: Vector2 = Input.get_vector("move_left", "move_right", "move_up", "move_down")
	var before: Vector3 = global_position
	velocity = Vector3(movement.x, 0.0, movement.y) * walk.speed
	move_and_slide()
	# Empurrando uma parede de frente ele fica parado, sem marchar no lugar.
	if global_position.distance_to(before) > MIN_STEP:
		_walk_time += delta
	else:
		_walk_time = 0.0
	facing = Facing.from_movement(movement, facing)


func dress(in_earth_clothes: bool) -> void:
	wears_earth_clothes = in_earth_clothes
	_sprite.texture = GameState.hero_or_default().sheet_for(in_earth_clothes)


func stop() -> void:
	set_physics_process(false)
	_walk_time = 0.0
	_show_frame()


## Parado por uma conversa ou por algo que está examinando.
func is_busy() -> bool:
	return not is_physics_processing()


## Para o herói e o vira para um lugar, enquanto ele conversa ou examina algo.
func stop_and_face(place: Vector3) -> void:
	stop()
	var direction: Vector3 = place - global_position
	facing = Facing.from_movement(Vector2(direction.x, direction.z), facing)


func resume() -> void:
	set_physics_process(true)


func _process(_delta: float) -> void:
	# A grama usa esta posição para se dobrar em volta dele.
	RenderingServer.global_shader_parameter_set(
		"hero_position", get_global_transform_interpolated().origin
	)


func _show_frame() -> void:
	var column: int = int(_walk_time * walk.frames_per_second) % COLUMNS
	_sprite.frame = facing * COLUMNS + column
