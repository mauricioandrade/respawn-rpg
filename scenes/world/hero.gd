class_name Hero
extends CharacterBody3D
## Herói no mapa: lê a entrada, anda no plano e troca o quadro da folha, com uma linha por direção.

## Na folha, a coluna 0 é parado e as outras oito são o ciclo da caminhada.
const COLUMNS: int = 9
const CYCLE: int = 8
const MIN_STEP: float = 0.004
## Um pé toca o chão a cada quatro quadros da folha, no segundo e no sexto.
const FRAMES_PER_STEP: int = 4
const STEP_ASIDE_SECONDS: float = 0.4

@export var walk: WalkConfig
@export var wears_earth_clothes: bool = false
## Depende do piso da sala.
@export var step_sound: AudioStream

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
		var steps: int = _steps()
		# Com o analógico pouco inclinado, o passo é mais lento.
		_walk_time += delta * movement.length()
		if _steps() > steps and step_sound != null:
			AudioBus.play(step_sound)
	else:
		_walk_time = 0.0
	facing = Facing.from_movement(movement, facing)


func dress(in_earth_clothes: bool) -> void:
	wears_earth_clothes = in_earth_clothes
	_sprite.texture = GameState.hero_or_default().sheet_for(in_earth_clothes, GameState.progress.forge.path)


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


## Use com await. Sai da frente de algo que vai se mexer e fica olhando.
func step_aside(place: Vector3, look_at_place: Vector3) -> void:
	await create_tween().tween_property(self, "global_position", place, STEP_ASIDE_SECONDS).finished
	stop_and_face(look_at_place)


func resume() -> void:
	set_physics_process(true)


func _process(_delta: float) -> void:
	# A grama usa esta posição para se dobrar em volta dele.
	RenderingServer.global_shader_parameter_set(
		"hero_position", get_global_transform_interpolated().origin
	)


func _steps() -> int:
	return int(_walk_time * walk.frames_per_second + FRAMES_PER_STEP - 1.0) / FRAMES_PER_STEP


func _show_frame() -> void:
	var column: int = 0
	if _walk_time > 0.0:
		column = 1 + int(_walk_time * walk.frames_per_second) % CYCLE
	_sprite.frame = facing * COLUMNS + column
