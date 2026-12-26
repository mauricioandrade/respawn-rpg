extends GutTest
## Joga o posto e o salão do começo ao fim, só com a tecla de interagir.

const STATION: String = "res://scenes/prologue/gas_station.tscn"
const HALL: String = "res://scenes/prologue/god_hall.tscn"
const HEROES: Array[String] = ["binga", "dodo", "daniel"]
const TEXT_LINES: int = 3
const FAST: float = 8.0
const TIMEOUT_FRAMES: int = 3000

var _has_left: bool = false


func before_each() -> void:
	_has_left = false
	Engine.time_scale = FAST


func after_each() -> void:
	Engine.time_scale = 1.0
	GameState.reset()


func _open(path: String) -> PrologueScene:
	var scene: PrologueScene = (load(path) as PackedScene).instantiate()
	scene.set("leave", func() -> void: _has_left = true)
	add_child_autofree(scene)
	return scene


func _press(scene: PrologueScene) -> void:
	var event := InputEventAction.new()
	event.action = &"interact"
	event.pressed = true
	for interface: String in ["DialogueUI", "ExamineUI"]:
		var was_playing: bool = (scene.get_node("DialogueUI") as DialogueUI).is_playing
		scene.get_node(interface)._unhandled_input(event)
		if was_playing:
			return


## Passa as falas até o herói poder andar de novo.
func _finish_talk(scene: PrologueScene) -> void:
	var interface: DialogueUI = scene.get_node("DialogueUI")
	while interface.is_playing:
		_press(scene)
	await wait_process_frames(2)


func _use(scene: PrologueScene, point: String, offset: Vector3) -> void:
	var place: ExaminePoint = scene.get_node("ExaminePoints/%s" % point)
	scene.hero.global_position = place.global_position + offset
	scene.hero.reset_physics_interpolation()
	await wait_process_frames(2)
	assert_true((scene.get_node("ExamineUI/Prompt") as Control).visible, "sem aviso em %s" % point)
	_press(scene)


func _until(condition: Callable) -> void:
	for i: int in TIMEOUT_FRAMES:
		if condition.call():
			return
		await get_tree().process_frame
	fail_test("demorou demais")


func test_gas_station_from_the_order_to_the_flash() -> void:
	var scene: GasStation = _open(STATION)
	var interface: DialogueUI = scene.get_node("DialogueUI")
	var pump: ExaminePoint = scene.get_node("ExaminePoints/Pump")
	var meter: FuelMeter = scene.get_node("FuelMeter")
	assert_true(interface.is_playing)
	await _finish_talk(scene)
	assert_not_null(pump.data, "antes do pedido a bomba só é examinada")
	await _use(scene, "Customer", Vector3(-1.4, 0.0, 0.6))
	assert_true(interface.is_playing)
	await _finish_talk(scene)
	await _use(scene, "Pump", Vector3(0.0, 0.0, 1.2))
	await _finish_talk(scene)
	assert_true(meter.is_running)
	# Enquanto a bomba enche, dá para puxar assunto.
	await _use(scene, "Customer", Vector3(-1.4, 0.0, 0.6))
	await _finish_talk(scene)
	await _until(func() -> bool: return pump.is_active)
	var before: float = meter.liters
	await _use(scene, "Pump", Vector3(0.0, 0.0, 1.2))
	await _finish_talk(scene)
	assert_gt(meter.liters, before, "desligar não adianta")
	assert_false(pump.is_active)
	await _use(scene, "Customer", Vector3(-1.4, 0.0, 0.6))
	await _finish_talk(scene)
	await _until(func() -> bool: return _has_left)
	assert_eq((scene.get_node("Flash/White") as ColorRect).color.a, 1.0)


func test_hall_gives_the_class_to_every_hero(id: String = use_parameters(HEROES)) -> void:
	GameState.hero = load("res://data/heroes/%s.tres" % id)
	var scene: GodHall = _open(HALL)
	var sprite: Sprite3D = scene.hero.get_node("Sprite3D")
	var portrait: TextureRect = scene.get_node("DialogueUI/Box/Portrait")
	assert_eq(sprite.texture, GameState.hero.earth_sheet)
	_press(scene)
	_press(scene)
	assert_eq(portrait.texture, GameState.hero.earth_portrait)
	await _finish_talk(scene)
	await _use(scene, "God", Vector3(0.0, 0.0, 1.0))
	await _finish_talk(scene)
	await _until(func() -> bool: return (scene.get_node("DialogueUI") as DialogueUI).is_playing)
	assert_eq(sprite.texture, GameState.hero.walk_sheet)
	# A segunda fala da regra é do herói, já com a classe.
	_press(scene)
	_press(scene)
	assert_eq(portrait.texture, GameState.hero.portrait)
	await _finish_talk(scene)
	await _until(func() -> bool: return _has_left)


func test_binga_comments_fit_in_the_station() -> void:
	var scene := _open(STATION)
	var label: Label = scene.get_node("ExamineUI/Box/Text")
	for point: ExaminePoint in scene.get_node("ExaminePoints").get_children():
		if point.data != null:
			label.text = point.data.line_for(&"binga")
			assert_ne(label.text, "", point.name)
			assert_lte(label.get_line_count(), TEXT_LINES, label.text)


func test_only_binga_has_a_prologue_and_it_exists() -> void:
	for id: String in HEROES:
		var hero: HeroData = load("res://data/heroes/%s.tres" % id)
		assert_eq(hero.prologue != "", id == "binga", id)
		if hero.prologue != "":
			assert_true(ResourceLoader.exists(hero.prologue))
	assert_true(ResourceLoader.exists(GameState.GOD_HALL))
