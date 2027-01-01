extends GutTest
## As peças soltas do cenário ficam onde o herói não pisa e não tapam quem joga.

const ROOMS: Array[String] = [
	"2a", "2b", "2c", "2d", "2e", "2f", "2g", "2h", "2i", "2j",
	"3a", "3b", "3c", "3d", "3e", "3f", "3g", "3i", "3j",
	"4a", "4b", "4c", "4d", "4e", "4f", "4g", "4h", "4i", "4j",
]
## Altura máxima do desenho na frente, perto da câmera. O herói tem umas 3,4.
const FRONT_HEIGHT: float = 1.4
const FRONT_Z: float = 6.0


func _open(id: String) -> Room:
	var room: Room = WorldRooms.quiet("room_%s" % id)
	add_child_autofree(room)
	return room


## Distância até a face de dentro da parede invisível: atrás de -1, na frente de 1.
func _wall(room: Room, side: String) -> float:
	return absf((room.get_node("Bounds/%s" % side) as Node3D).position.z) - 1.0


## Do chão até o pixel mais alto do quadro, em unidades, no tamanho 1.
func _drawn_height(pieces: Scatter, frame: int) -> float:
	var sheet: Texture2D = (pieces.material_override as ShaderMaterial).get_shader_parameter("albedo")
	var size := Vector2i(pieces.frame_size)
	var used: Rect2i = sheet.get_image().get_region(Rect2i(Vector2i(frame * size.x, 0), size)).get_used_rect()
	return (size.y - used.position.y) / Scatter.PIXELS_PER_UNIT


func test_big_pieces_stay_out_of_reach(id: String = use_parameters(ROOMS)) -> void:
	var room := _open(id)
	var pieces: Scatter = room.get_node("Props/Pieces")
	assert_gt(pieces.spots.size(), 2)
	var frames: float = (pieces.material_override as ShaderMaterial).get_shader_parameter("frames")
	for spot: Vector4 in pieces.spots:
		assert_true(spot.y < -_wall(room, "Back") or spot.y > _wall(room, "Front"), "peça no caminho: %s" % spot)
		assert_lt(spot.z, frames, "quadro que não existe")
		if spot.y > FRONT_Z:
			assert_lte(absf(spot.w) * _drawn_height(pieces, int(spot.z)), FRONT_HEIGHT, "alta demais na frente: %s" % spot)


func test_bits_fall_inside_the_room(id: String = use_parameters(ROOMS)) -> void:
	var bits: Scatter = _open(id).get_node("Props/Bits")
	var image: Image = bits.ground.get_image() if bits.ground != null else null
	var drawn: Array[Vector4] = bits._drawn()
	assert_eq(drawn.size(), bits.amount, "faltou lugar para todas")
	for piece: Vector4 in drawn:
		assert_true(bits.area.has_point(Vector2(piece.x, piece.y)))
		assert_true(image == null or bits._is_sand(image, Vector2(piece.x, piece.y)), "fora da areia")


func test_pieces_stand_on_the_dunes() -> void:
	var holder := Node3D.new()
	add_child_autofree(holder)
	var dune := MeshInstance3D.new()
	var ball := SphereMesh.new()
	ball.radius = 6.0
	ball.height = 4.0
	dune.mesh = ball
	holder.add_child(dune)
	var scatter := Scatter.new()
	holder.add_child(scatter)
	assert_almost_eq(scatter._dune_height(0.0, 0.0), 2.0 - Scatter.SINK, 0.001)
	assert_eq(scatter._dune_height(20.0, 0.0), 0.0)
