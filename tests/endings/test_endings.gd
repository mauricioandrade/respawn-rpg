extends GutTest
## Os dezoito finais e o verdadeiro: cada um monta o cenário, chega ao cartão e fica guardado.

const FILE: String = "user://test_final/finais.json"
const SCENE: String = "res://scenes/endings/ending.tscn"
const TITLE: String = "res://scenes/ui/title.tscn"
const KINDS: Array[StringName] = [&"voltar", &"ficar"]
const FAST: float = 40.0
const TIMEOUT: float = 60.0
const CARD_LINES: int = 3

var _left: Array[String] = []


func before_each() -> void:
	GameState.endings = EndingRepository.new(FILE)
	GameState.achievements = AchievementRepository.new(FILE.get_base_dir() + "/conquistas.json")
	GameState.bestiary = BestiaryRepository.new(FILE.get_base_dir() + "/criaturas.json")
	_left = []


func after_each() -> void:
	Engine.time_scale = 1.0
	GameState.reset()
	GameState.ending = null
	GameState.endings = EndingRepository.new(GameState.ENDINGS_FILE)
	GameState.achievements = AchievementRepository.new(GameState.ACHIEVEMENTS_FILE)
	GameState.bestiary = BestiaryRepository.new(GameState.BESTIARY_FILE)
	if not DirAccess.dir_exists_absolute(FILE.get_base_dir()):
		return
	for file: String in DirAccess.get_files_at(FILE.get_base_dir()):
		DirAccess.remove_absolute(FILE.get_base_dir().path_join(file))
	DirAccess.remove_absolute(FILE.get_base_dir())


func _begin(hero: StringName) -> void:
	GameState.begin(load("res://data/heroes/%s.tres" % hero), load("res://data/modes/aventura.tres"))


func _open() -> EndingScene:
	var scene: EndingScene = (load(SCENE) as PackedScene).instantiate()
	scene.leave = func(path: String) -> void: _left.append(path)
	add_child_autofree(scene)
	return scene


## Passa as falas e fecha o cartão, como quem aperta Enter sem parar.
func _watch(scene: EndingScene) -> void:
	Engine.time_scale = FAST
	var event := InputEventAction.new()
	event.action = &"interact"
	event.pressed = true
	var interface: DialogueUI = scene.get_node("DialogueUI")
	var card: EndingCard = scene.get_node("EndingCard")
	var press: Callable = func() -> bool:
		interface._unhandled_input(event)
		card._unhandled_input(event)
		return not _left.is_empty()
	await wait_until(press, TIMEOUT)


func test_every_hero_has_both_endings_with_an_empty_stage(hero: StringName = use_parameters(WorldRooms.HEROES)) -> void:
	for kind: StringName in KINDS:
		_begin(hero)
		GameState.choose_ending(kind)
		var ending: EndingData = GameState.ending
		assert_eq(ending.id, kind)
		assert_eq(ending.wears_earth_clothes, kind == &"voltar", "de volta com a roupa da Terra")
		assert_gt(ending.dialogue.lines_for(hero).size(), 3)
		var scene := _open()
		var stage: Node3D = scene._stage
		assert_null(stage.get_script(), "sem o roteiro da cena emprestada")
		assert_null(stage.get_node_or_null("Encounters"))
		assert_true(stage.get_children().all(func(part: Node) -> bool: return not part is CanvasLayer))
		var actor: Hero = stage.get_node("Hero")
		assert_true(actor.is_busy(), "ninguém anda no meio do final")
		assert_eq(actor.wears_earth_clothes, ending.wears_earth_clothes)
		scene.queue_free()
		await wait_process_frames(2)


func test_ending_is_remembered_and_goes_back_to_the_title() -> void:
	_begin(&"dodo")
	GameState.choose_ending(&"ficar")
	var scene := _open()
	await _watch(scene)
	assert_eq(_left, [TITLE] as Array[String])
	var record: EndingRecord = GameState.endings.read()
	assert_true(record.has_finished(&"dodo"))
	assert_eq(record.finished_among(GameState.CONFIG.heroes_to_finish), 1)
	assert_string_contains((scene.get_node("EndingCard/Screen/Count") as Label).text, "1 de 9")


func test_ninth_hero_opens_the_true_ending_only_once() -> void:
	var record := EndingRecord.new()
	for hero: StringName in WorldRooms.HEROES:
		if hero != &"pedro":
			record.add(hero, &"voltar")
	GameState.endings.write(record)
	_begin(&"pedro")
	GameState.choose_ending(&"voltar")
	await _watch(_open())
	assert_eq(_left, [SCENE] as Array[String])
	assert_eq(GameState.ending.id, GameState.TRUE_ENDING)
	_left.clear()
	await _watch(_open())
	assert_eq(_left, [TITLE] as Array[String])
	assert_true(GameState.endings.read().saw_true_ending)
	_left.clear()
	GameState.choose_ending(&"ficar")
	await _watch(_open())
	assert_eq(_left, [TITLE] as Array[String], "da segunda vez ele não toca sozinho")


func test_true_ending_gathers_the_nine_in_both_scenes() -> void:
	GameState.choose_true_ending()
	var hall: EndingData = GameState.ending
	for part: EndingData in [hall, hall.next]:
		assert_false(part.shows_hero)
		var sheets: Array = part.figures.map(func(figure: EndingFigure) -> Texture2D: return figure.sheet)
		for hero: StringName in WorldRooms.HEROES:
			assert_has(sheets, (load("res://data/heroes/%s.tres" % hero) as HeroData).walk_sheet, hero)
		assert_has(sheets, load("res://assets/npcs/expedito.png"))
		for figure: EndingFigure in part.figures:
			if "/herois/" not in figure.sheet.resource_path:
				continue
			assert_eq(figure.columns, Hero.COLUMNS, "a folha mudou de colunas")
			for frame: int in figure.sequence:
				assert_eq(frame % Hero.COLUMNS, 0, "no final ele fica parado")


func test_card_texts_fit() -> void:
	GameState.choose_true_ending()
	var card: EndingCard = _open().get_node("EndingCard")
	var summary: Label = card.get_node("Screen/Summary")
	for file: String in ResourceLoader.list_directory("res://data/endings"):
		var ending: EndingData = load("res://data/endings".path_join(file))
		summary.text = ending.summary
		assert_lte(summary.get_line_count(), CARD_LINES, file)


func test_everyone_needed_is_a_playable_hero() -> void:
	var needed: Array = GameState.CONFIG.heroes_to_finish.duplicate()
	needed.sort()
	var playable: Array = WorldRooms.HEROES.duplicate()
	playable.sort()
	assert_eq(needed, playable)
