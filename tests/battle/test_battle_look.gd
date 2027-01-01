extends GutTest
## Câmera da luta.

const PATH: String = "user://test_camera.json"
const FAR := Vector3(-6.0, 0.0, 0.0)


func before_each() -> void:
	Settings.load_from(PATH)


func after_each() -> void:
	if FileAccess.file_exists(PATH):
		DirAccess.remove_absolute(PATH)
	Settings.load_from(Settings.PATH)


func _camera() -> BattleCamera:
	var camera := BattleCamera.new()
	camera.fov = 26.0
	add_child_autofree(camera)
	return camera


func test_the_camera_opens_on_the_boss_and_comes_back() -> void:
	var camera := _camera()
	camera.stand_before(FAR)
	assert_lt(camera.fov, 20.0)
	assert_lt(camera.position.x, -2.0)
	camera.open()
	await wait_seconds(BattleCamera.OPENING_HOLD + BattleCamera.OPENING_SECONDS + 0.3)
	assert_almost_eq(camera.fov, 26.0, 0.01)
	assert_almost_eq(camera.position, Vector3.ZERO, Vector3.ONE * 0.01)


func test_a_heavy_hit_pushes_the_camera_and_lets_go() -> void:
	var camera := _camera()
	camera.kick()
	await wait_physics_frames(2)
	assert_lt(camera.fov, 25.9)
	await wait_seconds(1.0)
	assert_almost_eq(camera.fov, 26.0, 0.01)


func test_the_camera_stays_still_when_turned_off() -> void:
	Settings.toggle_camera()
	assert_false(SettingsData.read(PATH).moves_camera)
	var camera := _camera()
	camera.stand_before(FAR)
	await camera.open()
	camera.kick()
	camera.shake(0.8)
	camera.approach(1.0, FAR, 0.1)
	await wait_seconds(0.2)
	assert_almost_eq(camera.fov, 26.0, 0.001)
	assert_eq(camera.position, Vector3.ZERO)
	assert_eq(camera.h_offset, 0.0)


func test_heavy_moves_bring_the_camera_closer() -> void:
	for folder: String in ["res://data/enemies/", "res://data/enemies/rei/"]:
		for file: String in ResourceLoader.list_directory(folder):
			var resource: Resource = load(folder + file) if file.ends_with(".tres") else null
			if resource is EnemyData or resource is EnemyPhaseData:
				for move: EnemyMoveData in resource.moves:
					if move.is_heavy and move.effect != null:
						assert_gt(move.effect.zoom, 0.0, "%s: %s" % [file, move.display_name])
