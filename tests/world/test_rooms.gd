extends GutTest
## Anda pelas salas de verdade, com física, para achar quinas que travam.

const ROOMS: Array[String] = [
	"res://scenes/world/room_1a.tscn",
	"res://scenes/world/room_1d.tscn",
]
const HALF_WIDTH: Dictionary[String, float] = {
	"res://scenes/world/room_1a.tscn": 12.0,
	"res://scenes/world/room_1d.tscn": 16.0,
}
const HALF_DEPTH: Dictionary[String, float] = {
	"res://scenes/world/room_1a.tscn": 6.0,
	"res://scenes/world/room_1d.tscn": 7.0,
}
const ACTIONS: Array[StringName] = [&"move_left", &"move_right", &"move_up", &"move_down"]
const DIRECTIONS: Array[Vector2] = [
	Vector2.LEFT, Vector2.RIGHT, Vector2.UP, Vector2.DOWN,
	Vector2(-1, -1), Vector2(1, -1), Vector2(-1, 1), Vector2(1, 1),
]
const FAST: float = 16.0


func before_each() -> void:
	Engine.time_scale = FAST
	Engine.physics_ticks_per_second = 60 * int(FAST)
	# Um passo por quadro: vários seguidos sobrecarregam a fila de tarefas do Jolt.
	Engine.max_physics_steps_per_frame = 1


func after_each() -> void:
	_release()
	Engine.time_scale = 1.0
	Engine.physics_ticks_per_second = 60
	Engine.max_physics_steps_per_frame = 8


func _open(path: String) -> Room:
	var room: Room = (load(path) as PackedScene).instantiate()
	# Sem as saídas, para o teste não trocar de sala.
	for exit: Area3D in room.get_node("Exits").get_children():
		exit.monitoring = false
	for encounter: Area3D in room.get_node("Encounters").get_children():
		encounter.monitoring = false
	add_child_autofree(room)
	return room


func _hold(direction: Vector2) -> void:
	_release()
	if direction.x != 0.0:
		Input.action_press(&"move_left" if direction.x < 0.0 else &"move_right")
	if direction.y != 0.0:
		Input.action_press(&"move_up" if direction.y < 0.0 else &"move_down")


func _release() -> void:
	for action: StringName in ACTIONS:
		Input.action_release(action)


func _steps(amount: int) -> void:
	for i: int in amount:
		await get_tree().physics_frame


func test_hero_crosses_room_in_both_ways(path: String = use_parameters(ROOMS)) -> void:
	var room := _open(path)
	var edge: float = HALF_WIDTH[path] - 1.0
	var needed: int = int(2.0 * HALF_WIDTH[path] / room.hero.walk.speed * 60.0) + 60
	for side: float in [1.0, -1.0]:
		_hold(Vector2(side, 0.0))
		await _steps(needed)
		assert_gt(room.hero.position.x * side, edge, "não chegou à borda %s" % side)


func test_hero_stays_on_the_ground_plane(path: String = use_parameters(ROOMS)) -> void:
	var room := _open(path)
	for direction: Vector2 in DIRECTIONS:
		_hold(direction)
		await _steps(60)
	assert_almost_eq(room.hero.position.y, 0.0, 0.01)


## Solta heróis em uma grade, empurra em 8 direções e confere que sempre há para onde sair.
func test_no_spot_traps_the_hero(path: String = use_parameters(ROOMS)) -> void:
	var room := _open(path)
	await _steps(2)
	var starts: Array[Vector3] = _free_spots(room, HALF_WIDTH[path], HALF_DEPTH[path])
	var walkers: Array[Hero] = _spawn_walkers(room, starts)
	var limit := Vector2(HALF_WIDTH[path] + 2.1, HALF_DEPTH[path] + 0.1)
	var trapped: Array[String] = []
	for direction: Vector2 in DIRECTIONS:
		_move_all(walkers, starts)
		_hold(direction)
		await _steps(45)
		var pushed: Array[Vector3] = []
		for walker: Hero in walkers:
			pushed.append(walker.position)
		var escaped: Dictionary[int, bool] = {}
		for escape: Vector2 in DIRECTIONS:
			_move_all(walkers, pushed)
			_hold(escape)
			await _steps(15)
			for i: int in walkers.size():
				if walkers[i].position.distance_to(pushed[i]) > 0.5:
					escaped[i] = true
		for i: int in walkers.size():
			var is_outside: bool = absf(pushed[i].x) > limit.x or absf(pushed[i].z) > limit.y
			if is_outside or not escaped.has(i):
				trapped.append("%s indo para %s" % [starts[i], direction])
	assert_gt(starts.size(), 100, "poucos pontos livres testados")
	assert_eq(trapped, [] as Array[String])


func _free_spots(room: Room, half_width: float, half_depth: float) -> Array[Vector3]:
	var spots: Array[Vector3] = []
	for x: int in range(-int(half_width) + 1, int(half_width)):
		for z: int in range(-int(half_depth) + 1, int(half_depth)):
			var spot := Vector3(x, 0.0, z)
			if not room.hero.test_move(Transform3D(Basis.IDENTITY, spot), Vector3.ZERO):
				spots.append(spot)
	return spots


## Os heróis de teste não colidem entre si, só com o cenário.
func _spawn_walkers(room: Room, spots: Array[Vector3]) -> Array[Hero]:
	var scene: PackedScene = load("res://scenes/world/hero.tscn")
	var walkers: Array[Hero] = []
	for spot: Vector3 in spots:
		var walker: Hero = scene.instantiate()
		walker.collision_layer = 0
		walker.position = spot
		room.add_child(walker)
		walkers.append(walker)
	room.hero.collision_layer = 0
	return walkers


func _move_all(walkers: Array[Hero], spots: Array[Vector3]) -> void:
	for i: int in walkers.size():
		walkers[i].position = spots[i]


func test_sliding_along_wall_keeps_moving() -> void:
	var room := _open(ROOMS[0])
	room.hero.position = Vector3(-6.0, 0.0, 5.0)
	_hold(Vector2(1, 1))
	await _steps(90)
	# Encostado na borda da frente, a diagonal ainda anda para o lado.
	assert_gt(room.hero.position.x, -2.0)


func test_exits_lead_to_existing_spawns(path: String = use_parameters(ROOMS)) -> void:
	var room := _open(path)
	for exit: RoomExit in room.get_node("Exits").get_children():
		assert_true(ResourceLoader.exists(exit.target_room), exit.target_room)
		var target: Node = (load(exit.target_room) as PackedScene).instantiate()
		assert_not_null(target.get_node_or_null("Spawns/%s" % exit.target_spawn), exit.name)
		target.free()


func test_camera_stops_at_room_limits() -> void:
	var room := _open(ROOMS[0])
	room.hero.position.x = 11.0
	room.hero.reset_physics_interpolation()
	room.camera.snap_to_target()
	assert_eq(room.camera.position.x, room.camera.limit_x)
