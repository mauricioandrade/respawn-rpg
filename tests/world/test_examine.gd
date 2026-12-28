extends GutTest
## Todos os pontos têm fala de quem passa por eles, e a caixa abre, completa e fecha.

const TEXT_LINES: int = 3
## Pontos que só acordam depois de uma vitória.
const AFTER: Dictionary[String, StringName] = {"room_5j": &"5j_rei"}


func after_each() -> void:
	GameState.reset()


func _open(id: String) -> Room:
	if AFTER.has(id):
		GameState.progress.clear(AFTER[id])
	var room: Room = WorldRooms.quiet(id)
	add_child_autofree(room)
	return room


func _press(interface: ExamineUI) -> void:
	var event := InputEventAction.new()
	event.action = &"interact"
	event.pressed = true
	interface._unhandled_input(event)


func test_every_hero_has_a_line_that_fits(id: String = use_parameters(WorldRooms.rooms())) -> void:
	var room := _open(id)
	var label: Label = room.get_node("ExamineUI/Box/Text")
	assert_gt(room.get_node("ExaminePoints").get_child_count(), 0)
	for point: ExaminePoint in room.get_node("ExaminePoints").get_children():
		# Sem fala: é um ponto de ação, e alguém precisa responder.
		if point.data == null:
			assert_true(point.used.has_connections(), "%s não faz nada" % point.name)
			continue
		for hero: StringName in WorldRooms.visitors(id):
			var line: String = point.data.line_for(hero)
			assert_ne(line, "", "%s sem fala de %s" % [point.name, hero])
			label.text = line
			assert_lte(label.get_line_count(), TEXT_LINES, line)


func test_hero_can_reach_every_point(id: String = use_parameters(WorldRooms.rooms())) -> void:
	var room := _open(id)
	await wait_physics_frames(2)
	var points: Array[ExaminePoint] = []
	points.assign(room.get_node("ExaminePoints").get_children())
	for point: ExaminePoint in points:
		var is_reachable: bool = false
		for x: int in range(-6, 7):
			for z: int in range(-6, 7):
				var spot: Vector3 = point.global_position + Vector3(x, 0.0, z) * 0.4
				var is_free: bool = not room.hero.test_move(Transform3D(Basis.IDENTITY, spot), Vector3.ZERO)
				if is_free and ExaminePoint.nearest(points, spot) == point:
					is_reachable = true
		assert_true(is_reachable, point.name)


func test_box_opens_completes_and_closes() -> void:
	GameState.hero = load("res://data/heroes/dodo.tres")
	var room := _open("room_1d")
	var interface: ExamineUI = room.get_node("ExamineUI")
	var text: Label = interface.get_node("Box/Text")
	room.hero.position = Vector3(-9.5, 0.0, -0.8)
	await wait_process_frames(2)
	assert_true((interface.get_node("Prompt") as Control).visible)
	_press(interface)
	assert_true(interface.is_talking)
	assert_false(room.hero.is_physics_processing(), "parado durante a fala")
	assert_eq(room.hero.facing, Facing.Direction.UP, "olha para a bomba")
	assert_string_contains(text.text, "Isso cai na prova")
	_press(interface)
	await wait_process_frames(2)
	assert_eq(text.visible_characters, text.text.length())
	_press(interface)
	assert_false(interface.is_talking)
	assert_true(room.hero.is_physics_processing())


func test_no_prompt_far_from_everything() -> void:
	var room := _open("room_1a")
	room.hero.position = Vector3(-8.0, 0.0, 5.0)
	await wait_process_frames(2)
	_press(room.get_node("ExamineUI") as ExamineUI)
	assert_false((room.get_node("ExamineUI/Prompt") as Control).visible)
	assert_false((room.get_node("ExamineUI") as ExamineUI).is_talking)
