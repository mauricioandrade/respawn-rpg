@tool
class_name Scatter
extends MultiMeshInstance3D
## Peças soltas do cenário, desenhadas de uma vez só. Não têm colisão: as grandes ficam onde o herói não pisa.
## Onde houver uma duna irmã, a peça assenta em cima dela.
## O desenho vem do material, uma folha com um quadro por peça e o pé na borda de baixo.

const PIXELS_PER_UNIT: float = 18.0
const GROUND_PIXELS: float = 16.0
const GROUND_ORIGIN := Vector2(-28.0, -12.0)
## Vermelho menos azul do chão: areia passa, óleo, laje e chapa não.
const SAND_WARMTH: float = 0.16
## Quanto o pé afunda na duna, para não ficar no ar na encosta.
const SINK: float = 0.25

## Tamanho de um quadro da folha, em pixels.
@export var frame_size := Vector2(96.0, 64.0)
## Peças postas à mão: x, z, quadro e tamanho. Tamanho negativo espelha.
@export var spots: Array[Vector4] = []
@export_group("Sorteadas")
@export var amount: int = 0
@export var frames: Array[int] = [0]
@export var area := Rect2(-18.0, -6.0, 36.0, 12.0)
## Com a textura do chão, só cai na areia.
@export var ground: Texture2D
@export var random_seed: int = 7


func _ready() -> void:
	var pieces: Array[Vector4] = spots + _drawn()
	var mesh := MultiMesh.new()
	mesh.transform_format = MultiMesh.TRANSFORM_3D
	mesh.use_colors = true
	mesh.use_custom_data = true
	var quad := QuadMesh.new()
	quad.size = frame_size / PIXELS_PER_UNIT
	mesh.mesh = quad
	mesh.instance_count = pieces.size()
	for i: int in pieces.size():
		var piece: Vector4 = pieces[i]
		var size: float = absf(piece.w)
		var place := Vector3(piece.x, quad.size.y * size * 0.5 + _dune_height(piece.x, piece.y), piece.y)
		mesh.set_instance_transform(i, Transform3D(Basis.from_scale(Vector3.ONE * size), place))
		mesh.set_instance_color(i, Color.WHITE)
		mesh.set_instance_custom_data(i, Color(piece.z, 1.0 if piece.w < 0.0 else 0.0, 0.0))
	multimesh = mesh


# As dunas são esferas achatadas ao lado deste nó.
func _dune_height(x: float, z: float) -> float:
	var highest: float = 0.0
	for node: Node in get_parent().get_children():
		var dune := node as MeshInstance3D
		if dune == null or not dune.mesh is SphereMesh:
			continue
		var ball: SphereMesh = dune.mesh
		var away: Vector3 = Vector3(x, 0.0, z) - dune.position
		var flat := Vector2(away.x / dune.scale.x, away.z / dune.scale.z) / ball.radius
		if flat.length() < 1.0:
			highest = maxf(highest, dune.position.y + ball.height * 0.5 * dune.scale.y * sqrt(1.0 - flat.length_squared()) - SINK)
	return highest


func _drawn() -> Array[Vector4]:
	var rng := RandomNumberGenerator.new()
	rng.seed = random_seed
	var image: Image = ground.get_image() if ground != null else null
	var pieces: Array[Vector4] = []
	for attempt: int in amount * 10:
		if pieces.size() == amount:
			break
		var spot := Vector2(rng.randf_range(area.position.x, area.end.x), rng.randf_range(area.position.y, area.end.y))
		if image != null and not _is_sand(image, spot):
			continue
		var size: float = rng.randf_range(0.45, 0.8) * (1.0 if rng.randf() < 0.5 else -1.0)
		pieces.append(Vector4(spot.x, spot.y, frames[rng.randi_range(0, frames.size() - 1)], size))
	return pieces


func _is_sand(image: Image, spot: Vector2) -> bool:
	for side: float in [-0.5, 0.5]:
		var pixel := Vector2i((spot + Vector2(side, 0.0) - GROUND_ORIGIN) * GROUND_PIXELS)
		if not Rect2i(Vector2i.ZERO, image.get_size()).has_point(pixel):
			return false
		var color: Color = image.get_pixelv(pixel)
		if color.r - color.b < SAND_WARMTH:
			return false
	return true


# Gerado ao abrir a cena; não precisa ser salvo no .tscn.
func _validate_property(property: Dictionary) -> void:
	if property.name == "multimesh":
		property.usage = PROPERTY_USAGE_NONE
