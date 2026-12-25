extends GutTest


func test_four_directions_match_sheet_rows() -> void:
	var down := Facing.Direction.DOWN
	assert_eq(Facing.from_movement(Vector2.DOWN, down), 0)
	assert_eq(Facing.from_movement(Vector2.LEFT, down), 1)
	assert_eq(Facing.from_movement(Vector2.RIGHT, down), 2)
	assert_eq(Facing.from_movement(Vector2.UP, down), 3)


func test_diagonal_uses_side_view() -> void:
	var up := Facing.Direction.UP
	assert_eq(Facing.from_movement(Vector2(-0.7, 0.7), up), Facing.Direction.LEFT)
	assert_eq(Facing.from_movement(Vector2(0.7, -0.7), up), Facing.Direction.RIGHT)


func test_stopping_keeps_direction() -> void:
	assert_eq(Facing.from_movement(Vector2.ZERO, Facing.Direction.UP), Facing.Direction.UP)
