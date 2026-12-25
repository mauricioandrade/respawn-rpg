class_name RoomCamera
extends Camera3D
## Segue o herói só na horizontal, com leve atraso. O foco da lente acompanha a distância dele.

const FOLLOW_SPEED: float = 4.0
const SHARP_BEHIND: float = 4.0
const SHARP_AHEAD: float = 2.5

@export var target: Node3D
## Até onde a câmera vai para cada lado, a partir do centro da sala.
@export var limit_x: float = 5.0


func _ready() -> void:
	physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	snap_to_target()


func _process(delta: float) -> void:
	_follow(1.0 - exp(-FOLLOW_SPEED * delta))


func snap_to_target() -> void:
	_follow(1.0)


func _follow(weight: float) -> void:
	var focus: Vector3 = target.get_global_transform_interpolated().origin
	position.x = lerpf(position.x, clampf(focus.x, -limit_x, limit_x), weight)
	var lens: CameraAttributesPractical = attributes
	var distance: float = position.z - focus.z
	lens.dof_blur_far_distance = lerpf(lens.dof_blur_far_distance, distance + SHARP_BEHIND, weight)
	lens.dof_blur_near_distance = lerpf(lens.dof_blur_near_distance, distance - SHARP_AHEAD, weight)
