@tool
class_name Ridge
extends MeshInstance3D
## Silhueta de morros no horizonte, com pinheiros opcionais na mesma malha.

const WIDTH: float = 330.0
const SEGMENTS: int = 140
const BOTTOM: float = -4.0

## Cada morro: centro em x, largura em y, altura em z.
@export var hills: Array[Vector3] = []
@export var base_height: float = 0.0
@export var color: Color = Color.BLACK
@export var pines: int = 0
@export var pine_size: float = 2.0
## Faixa de x, dos dois lados, onde os pinheiros nascem.
@export var pine_range := Vector2(24.0, 74.0)
@export var random_seed: int = 7


func _ready() -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = random_seed
	var surface := SurfaceTool.new()
	surface.begin(Mesh.PRIMITIVE_TRIANGLES)
	for i: int in SEGMENTS:
		var left: float = WIDTH * (float(i) / SEGMENTS - 0.5)
		var right: float = WIDTH * (float(i + 1) / SEGMENTS - 0.5)
		var top_left := Vector3(left, _height_at(left), 0.0)
		var top_right := Vector3(right, _height_at(right), 0.0)
		_add_triangle(surface, Vector3(left, BOTTOM, 0.0), top_left, top_right)
		_add_triangle(surface, Vector3(left, BOTTOM, 0.0), top_right, Vector3(right, BOTTOM, 0.0))
	for i: int in pines:
		var side: float = -1.0 if rng.randf() < 0.5 else 1.0
		var x: float = side * rng.randf_range(pine_range.x, pine_range.y)
		var size: float = pine_size * rng.randf_range(0.7, 1.3)
		for tier: int in 3:
			var half: float = size * (0.62 - tier * 0.15)
			var foot: float = _height_at(x) + size * (tier * 0.62 - 0.1)
			_add_triangle(
				surface,
				Vector3(x - half, foot, 0.1),
				Vector3(x, foot + size * 1.2, 0.1),
				Vector3(x + half, foot, 0.1)
			)
	mesh = surface.commit()
	var material := StandardMaterial3D.new()
	material.shading_mode = BaseMaterial3D.SHADING_MODE_UNSHADED
	material.albedo_color = color
	material_override = material


func _height_at(x: float) -> float:
	var height: float = base_height + sin(x * 0.9) * 0.18
	for hill: Vector3 in hills:
		height += hill.z * exp(-pow((x - hill.x) / hill.y, 2.0))
	return height


func _add_triangle(surface: SurfaceTool, a: Vector3, b: Vector3, c: Vector3) -> void:
	surface.add_vertex(a)
	surface.add_vertex(b)
	surface.add_vertex(c)


# Gerados ao abrir a cena; não precisam ser salvos no .tscn.
func _validate_property(property: Dictionary) -> void:
	if property.name in ["mesh", "material_override"]:
		property.usage = PROPERTY_USAGE_NONE
