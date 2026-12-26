extends GutTest
## Joga os prólogos e o salão do começo ao fim, só com a tecla de interagir.

const STATION: String = "res://scenes/prologue/gas_station.tscn"
const CLASSROOM: String = "res://scenes/prologue/classroom.tscn"
const BEDROOM: String = "res://scenes/prologue/bedroom.tscn"
const ALLEY: String = "res://scenes/prologue/back_alley.tscn"
const STOCKROOM: String = "res://scenes/prologue/stockroom.tscn"
const HALL: String = "res://scenes/prologue/god_hall.tscn"
const HEROES: Array[String] = ["binga", "dodo", "daniel", "gustavo", "serginho"]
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


func _until_talking(scene: PrologueScene) -> void:
	var interface: DialogueUI = scene.get_node("DialogueUI")
	await _until(func() -> bool: return interface.is_playing)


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


func test_classroom_from_the_first_sentence_to_the_fall() -> void:
	GameState.hero = load("res://data/heroes/dodo.tres")
	var scene: Classroom = _open(CLASSROOM)
	var board: Sprite3D = scene.get_node("Props/Board")
	var in_front := Vector3(0.0, 0.0, 1.2)
	await _finish_talk(scene)
	await _use(scene, "Board", in_front)
	await _finish_talk(scene)
	assert_eq(board.frame, 1)
	await _use(scene, "Class", Vector3(0.5, 0.0, 0.0))
	await _finish_talk(scene)
	await _use(scene, "Board", in_front)
	await _finish_talk(scene)
	assert_eq(board.frame, 2)
	await _use(scene, "Chair", in_front)
	await _until_talking(scene)
	await _finish_talk(scene)
	await _use(scene, "Board", in_front)
	await _until_talking(scene)
	assert_eq(board.frame, 3)
	assert_gt(scene.hero.position.y, 1.0, "em cima da cadeira")
	await _finish_talk(scene)
	await _until(func() -> bool: return _has_left)
	assert_eq((scene.get_node("Flash/White") as ColorRect).color.a, 1.0)


func test_bedroom_from_the_queue_to_the_defeat() -> void:
	GameState.hero = load("res://data/heroes/daniel.tres")
	var scene: Bedroom = _open(BEDROOM)
	var meter: MatchMeter = scene.get_node("MatchMeter")
	await _finish_talk(scene)
	await _use(scene, "Computer", Vector3(0.0, 0.0, 1.0))
	await _finish_talk(scene)
	assert_true(meter.visible)
	await _until_talking(scene)
	assert_gt(meter.rage, 0.0)
	await _finish_talk(scene)
	await _use(scene, "Window", Vector3(0.0, 0.0, 1.0))
	await _finish_talk(scene)
	await _use(scene, "Bed", Vector3(0.0, 0.0, 1.0))
	assert_lte(meter.rage, 20.0, "respirar acalma")
	await _finish_talk(scene)
	await _use(scene, "Computer", Vector3(0.0, 0.0, 1.0))
	await _finish_talk(scene)
	await _until(func() -> bool: return _has_left)
	assert_eq((meter.get_node("Ending/Text") as Label).text, "Você morreu")


func test_alley_from_the_hiding_place_to_the_dark() -> void:
	GameState.hero = load("res://data/heroes/gustavo.tres")
	var scene: BackAlley = _open(ALLEY)
	var stone: Node3D = scene.get_node("Props/Stone")
	await _finish_talk(scene)
	await _use(scene, "Hide", Vector3(0.0, 0.0, 1.0))
	await _until_talking(scene)
	assert_lt(scene.hero.position.z, -3.0, "atrás da caçamba")
	await _finish_talk(scene)
	assert_true(scene.hero.test_move(scene.hero.global_transform, Vector3(4.0, 0.0, 0.0)), "não sai do esconderijo")
	await _use(scene, "Stone", Vector3.ZERO)
	assert_false(stone.visible)
	await _finish_talk(scene)
	await _use(scene, "Throw", Vector3.ZERO)
	await _until_talking(scene)
	assert_lt(stone.global_position.distance_to(scene.hero.global_position), 4.0, "caiu em cima dele")
	await _finish_talk(scene)
	await _until_talking(scene)
	assert_eq((scene.get_node("Flash/White") as ColorRect).color, Color.BLACK)
	await _finish_talk(scene)
	await _until(func() -> bool: return _has_left)


func test_stockroom_from_the_pile_to_the_dark() -> void:
	GameState.hero = load("res://data/heroes/serginho.tres")
	var scene: Stockroom = _open(STOCKROOM)
	var in_front := Vector3(0.0, 0.0, 1.2)
	await _finish_talk(scene)
	for layer: String in ["Layer3", "Layer4"]:
		var piled: Node3D = scene.get_node("Pile/" + layer)
		assert_false(piled.visible)
		await _use(scene, "Pallet", in_front)
		await _use(scene, "Pile", in_front)
		assert_true(piled.visible)
		await _finish_talk(scene)
	# A última camada emenda o aviso da loja com a latinha torta.
	await _finish_talk(scene)
	assert_true((scene.get_node("Pile/CrookedCan") as Node3D).visible)
	await _use(scene, "Pile", in_front)
	await _until(func() -> bool: return _has_left)
	assert_eq((scene.get_node("Flash/White") as ColorRect).color, Color.BLACK)


func test_comments_fit_in_every_prologue() -> void:
	for id: String in HEROES:
		var hero: HeroData = load("res://data/heroes/%s.tres" % id)
		var scene := _open(hero.prologue)
		var label: Label = scene.get_node("ExamineUI/Box/Text")
		for point: ExaminePoint in scene.get_node("ExaminePoints").get_children():
			if point.data != null:
				label.text = point.data.line_for(hero.id)
				assert_ne(label.text, "", point.name)
				assert_lte(label.get_line_count(), TEXT_LINES, label.text)


func test_every_hero_has_a_prologue_and_a_first_room() -> void:
	for id: String in HEROES:
		var hero: HeroData = load("res://data/heroes/%s.tres" % id)
		assert_true(ResourceLoader.exists(hero.prologue), id)
		var room: Node = (load(GameState.room_path(hero.first_room)) as PackedScene).instantiate()
		assert_not_null(room.get_node_or_null("Spawns/%s" % GameState.FIRST_SPAWN), id)
		room.free()
	assert_true(ResourceLoader.exists(GameState.GOD_HALL))
