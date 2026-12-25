@tool
class_name Foliage
extends MultiMeshInstance3D
## Copa feita de folhas em pixel art espalhadas na superfície de esferas.

const LEAF_SIZE: float = 1.25

## Cada esfera: centro em xyz, raio em w.
@export var blobs: Array[Vector4] = []
@export var leaves_per_radius: int = 20
@export var tint: Color = Color.WHITE
@export var random_seed: int = 7


func _ready() -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = random_seed
	var transforms: Array[Transform3D] = []
	var top: float = 0.01
	for blob: Vector4 in blobs:
		top = maxf(top, blob.y + blob.w)
		for i: int in roundi(leaves_per_radius * blob.w):
			var height: float = rng.randf_range(-1.0, 1.0)
			var angle: float = rng.randf_range(0.0, TAU)
			var ring: float = sqrt(1.0 - height * height)
			var spot := Vector3(cos(angle) * ring, height, sin(angle) * ring) * blob.w
			var size: float = rng.randf_range(0.8, 1.2) * LEAF_SIZE * minf(1.0, 0.5 + blob.w * 0.5)
			var leaf_basis := Basis(Vector3.BACK, rng.randf_range(-0.5, 0.5)).scaled(Vector3.ONE * size)
			transforms.append(Transform3D(leaf_basis, Vector3(blob.x, blob.y, blob.z) + spot))
	var mesh := MultiMesh.new()
	mesh.transform_format = MultiMesh.TRANSFORM_3D
	mesh.use_colors = true
	mesh.mesh = QuadMesh.new()
	mesh.instance_count = transforms.size()
	for i: int in transforms.size():
		mesh.set_instance_transform(i, transforms[i])
		# Folhas de baixo ficam mais escuras.
		var shade: float = 0.6 + 0.5 * transforms[i].origin.y / top + rng.randf_range(-0.1, 0.1)
		mesh.set_instance_color(i, Color(tint.r * shade, tint.g * shade, tint.b * shade))
	multimesh = mesh


# Gerado ao abrir a cena; não precisa ser salvo no .tscn.
func _validate_property(property: Dictionary) -> void:
	if property.name == "multimesh":
		property.usage = PROPERTY_USAGE_NONE
