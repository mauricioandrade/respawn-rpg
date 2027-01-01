extends GutTest
## Câmera da luta, desenho das habilidades no menu e símbolos dos golpes.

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


func test_every_skill_has_an_icon_that_fits_the_box() -> void:
	for file: String in ResourceLoader.list_directory("res://data/skills"):
		var skill: SkillData = load("res://data/skills/" + file)
		assert_not_null(skill.icon, file)
		if skill.icon != null:
			assert_eq(skill.icon.get_size(), Vector2(24, 24), file)


func test_skills_of_the_same_hero_do_not_share_icons() -> void:
	for file: String in ResourceLoader.list_directory("res://data/heroes"):
		if not file.ends_with("_batalha.tres"):
			continue
		var data: HeroBattleData = load("res://data/heroes/" + file)
		var seen: Array[Texture2D] = []
		for skill: SkillData in data.skills:
			assert_does_not_have(seen, skill.icon, "%s: %s" % [file, skill.display_name])
			seen.append(skill.icon)


func test_each_move_shows_what_to_expect() -> void:
	var move := EnemyMoveData.new()
	move.power = 10.0
	assert_eq(move.kind(), EnemyMoveData.Kind.STRIKE)
	move.magic_drain = 5
	assert_eq(move.kind(), EnemyMoveData.Kind.HEX)
	move.is_heavy = true
	assert_eq(move.kind(), EnemyMoveData.Kind.HEAVY)
	move.concentration = 0.2
	assert_eq(move.kind(), EnemyMoveData.Kind.SPELL)
	var help := EnemyMoveData.new()
	help.heal_ratio = 0.2
	assert_eq(help.kind(), EnemyMoveData.Kind.SUPPORT)


func test_the_symbol_sheet_has_one_for_each_kind() -> void:
	assert_eq(EnemyPlate.SYMBOLS.get_width(), roundi(EnemyPlate.SYMBOL) * EnemyMoveData.Kind.size())


func test_heavy_moves_bring_the_camera_closer() -> void:
	for folder: String in ["res://data/enemies/", "res://data/enemies/rei/"]:
		for file: String in ResourceLoader.list_directory(folder):
			var resource: Resource = load(folder + file) if file.ends_with(".tres") else null
			if resource is EnemyData or resource is EnemyPhaseData:
				for move: EnemyMoveData in resource.moves:
					if move.is_heavy and move.effect != null:
						assert_gt(move.effect.zoom, 0.0, "%s: %s" % [file, move.display_name])


func _hero(sheet: Texture2D) -> BattleUnit:
	var unit := BattleUnit.new()
	add_child_autofree(unit)
	unit.setup(sheet, false)
	return unit


func test_every_hero_sheet_matches_its_frame_set() -> void:
	for folder: String in ["res://data/heroes/", "res://data/forge/paths/"]:
		for file: String in ResourceLoader.list_directory(folder):
			var resource: Resource = load(folder + file)
			if resource is HeroData or resource is WeaponPathData:
				var sheet: Texture2D = resource.battle_sheet
				assert_eq(Vector2i(sheet.get_size()), Vector2i(128 * FrameSet.of_hero(sheet).count, 96), file)


func test_the_forged_weapons_keep_the_frames_of_the_hero() -> void:
	for file: String in ResourceLoader.list_directory("res://data/heroes"):
		var hero: HeroData = load("res://data/heroes/" + file) as HeroData
		if hero == null:
			continue
		for path: String in ["furia", "guarda", "oficio"]:
			var weapon: WeaponPathData = load("res://data/forge/paths/%s_%s.tres" % [hero.id, path])
			assert_eq(weapon.battle_sheet.get_width(), hero.battle_sheet.get_width(), weapon.resource_path)


func test_the_hero_with_a_long_sheet_falls_and_stays_on_the_floor() -> void:
	var unit := _hero(load("res://assets/herois/binga_batalha.png"))
	watch_signals(unit)
	await unit.fall(false)
	var sprite: Sprite3D = unit.get_child(0)
	assert_eq(sprite.frame, 22)
	assert_eq(sprite.rotation.z, 0.0)
	assert_true(unit.visible)
	assert_signal_not_emitted(unit, "vanishing")


func test_the_hero_cheers_when_there_is_a_pose_for_it() -> void:
	var unit := _hero(load("res://assets/herois/binga_batalha.png"))
	unit.celebrate()
	await wait_seconds(0.5)
	assert_has([24, 25], unit.get_child(0).frame)
	var other := _hero(ImageTexture.create_from_image(Image.create_empty(1152, 96, false, Image.FORMAT_RGBA8)))
	other.celebrate()
	await wait_seconds(0.3)
	assert_has([0, 1], other.get_child(0).frame)
