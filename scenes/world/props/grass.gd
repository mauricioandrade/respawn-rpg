@tool
class_name Grass
extends MultiMeshInstance3D
## Espalha tufos só onde a textura do chão é verde.

const PIXELS_PER_UNIT: float = 16.0
const GROUND_ORIGIN := Vector2(-28.0, -12.0)
const TUFT_FRAMES: int = 3

@export var ground: Texture2D
## Igual ao espelhamento do chão desta sala.
@export var mirrored: bool = false
@export var area := Rect2(-26.0, -7.0, 52.0, 18.0)
@export var amount: int = 600
@export var random_seed: int = 7


func _ready() -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = random_seed
	var image: Image = ground.get_image()
	var spots: Array[Vector2] = []
	for attempt: int in amount * 10:
		if spots.size() == amount:
			break
		var spot := Vector2(
			rng.randf_range(area.position.x, area.end.x), rng.randf_range(area.position.y, area.end.y)
		)
		if _is_grass(image, spot + Vector2(0.5, 0.0)) and _is_grass(image, spot - Vector2(0.5, 0.0)):
			spots.append(spot)
	var mesh := MultiMesh.new()
	mesh.transform_format = MultiMesh.TRANSFORM_3D
	mesh.use_colors = true
	mesh.use_custom_data = true
	mesh.mesh = QuadMesh.new()
	mesh.instance_count = spots.size()
	for i: int in spots.size():
		var size: float = rng.randf_range(0.6, 0.95)
		var place := Vector3(spots[i].x, size * 0.46, spots[i].y)
		mesh.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3.ONE * size), place))
		var shade: float = rng.randf_range(0.75, 1.1)
		mesh.set_instance_color(i, Color(shade, shade, shade))
		# O terceiro quadro tem flores e aparece menos.
		var frame: int = TUFT_FRAMES - 1 if rng.randf() < 0.12 else rng.randi_range(0, 1)
		mesh.set_instance_custom_data(i, Color(frame, 0.0, 0.0))
	multimesh = mesh


func _is_grass(image: Image, spot: Vector2) -> bool:
	var x: float = -spot.x if mirrored else spot.x
	var pixel := Vector2i((Vector2(x, spot.y) - GROUND_ORIGIN) * PIXELS_PER_UNIT)
	if not Rect2i(Vector2i.ZERO, image.get_size()).has_point(pixel):
		return false
	var color: Color = image.get_pixelv(pixel)
	return color.g > color.r and color.g > color.b


# Gerado ao abrir a cena; não precisa ser salvo no .tscn.
func _validate_property(property: Dictionary) -> void:
	if property.name == "multimesh":
		property.usage = PROPERTY_USAGE_NONE
