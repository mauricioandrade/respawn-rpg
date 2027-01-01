extends GutTest
## Passa pela tela de seleção com teclado e mouse e confere o que ela escolhe.

const DIRECTORY: String = "user://test_select_saves"
const HEROES: Array[StringName] = [&"binga", &"dodo", &"daniel", &"gustavo", &"serginho", &"rael", &"mauricio", &"anderson", &"pedro"]

var _original_saves: SaveRepository
var _screen: HeroSelect
var _chosen: Array = []
var _progress: ProgressSnapshot


func before_all() -> void:
	_original_saves = GameState.saves


func before_each() -> void:
	GameState.saves = SaveRepository.new(DIRECTORY)
	GameState.achievements = AchievementRepository.new(DIRECTORY + "/conquistas.json")
	GameState.bestiary = BestiaryRepository.new(DIRECTORY + "/criaturas.json")
	GameState.endings = EndingRepository.new(DIRECTORY.path_join("finais.json"))
	GameState.challenges = ChallengeRepository.new(DIRECTORY.path_join("desafios.json"))
	_clear()
	_chosen = []
	_screen = (load("res://scenes/ui/hero_select.tscn") as PackedScene).instantiate()
	_screen.enter_world = func(
		hero: HeroData, mode: ModeData, room: StringName, spawn: StringName, progress: ProgressSnapshot
	) -> void:
		_progress = progress
		_chosen = [hero.id, mode.id, room, spawn]
	_screen.start_campaign = func(hero: HeroData, mode: ModeData) -> void: _chosen = [hero.id, mode.id]
	add_child_autofree(_screen)


func after_all() -> void:
	_clear()
	DirAccess.remove_absolute(DIRECTORY)
	GameState.saves = _original_saves
	GameState.endings = EndingRepository.new(GameState.ENDINGS_FILE)
	GameState.challenges = ChallengeRepository.new(GameState.CHALLENGES_FILE)
	GameState.achievements = AchievementRepository.new(GameState.ACHIEVEMENTS_FILE)
	GameState.bestiary = BestiaryRepository.new(GameState.BESTIARY_FILE)
	GameState.reset()


func _clear() -> void:
	if DirAccess.dir_exists_absolute(DIRECTORY):
		for file: String in DirAccess.get_files_at(DIRECTORY):
			DirAccess.remove_absolute(DIRECTORY.path_join(file))


func _press(actions: Array[StringName]) -> void:
	for action: StringName in actions:
		var event := InputEventAction.new()
		event.action = action
		event.pressed = true
		_screen._unhandled_input(event)


func _title() -> String:
	return (_screen.get_node("Screen/SideTitle") as Label).text


func test_new_campaign_uses_default_mode() -> void:
	_press([&"ui_accept", &"ui_accept"])
	assert_eq(_chosen, [&"binga", &"aventura"])


func test_arrows_wrap_around_heroes_and_modes() -> void:
	_press([&"move_left", &"ui_accept", &"move_down", &"ui_accept"])
	assert_eq(_chosen, [HEROES[-1], &"isekai_raiz"])


func test_line_moves_until_the_chosen_hero_is_on_screen() -> void:
	var more_left: Label = _screen.get_node("Screen/MoreLeft")
	var more_right: Label = _screen.get_node("Screen/MoreRight")
	assert_false(more_left.visible)
	assert_true(more_right.visible)
	for i: int in HEROES.size() * 2:
		_press([&"move_right"])
		var column: Control = _screen.get_node("Screen/Columns").get_child((i + 1) % HEROES.size())
		var picture: TextureRect = column.get_child(0)
		assert_true(column.visible)
		assert_between(picture.global_position.x / _screen.scale.x, 0.0, 400.0)
	_press([&"move_left"])
	assert_true(more_left.visible)
	assert_false(more_right.visible)


func test_continue_goes_back_to_saved_room() -> void:
	GameState.saves.write(SaveData.new(&"dodo", &"historia", &"room_1d", &"FromLeft"))
	_press([&"move_right", &"ui_accept", &"ui_accept"])
	assert_eq(_chosen, [&"dodo", &"historia", &"room_1d", &"FromLeft"])


func test_continue_brings_the_progress_back() -> void:
	var saved := ProgressSnapshot.new()
	saved.level = 3
	GameState.saves.write(SaveData.new(&"binga", &"aventura", &"room_1d", &"FromLeft", saved))
	_press([&"ui_accept", &"ui_accept"])
	assert_eq(_progress.level, 3)


func test_new_campaign_over_a_save_asks_first() -> void:
	GameState.saves.write(SaveData.new(&"binga", &"historia", &"room_1d", &"FromLeft"))
	_press([&"ui_accept", &"move_down", &"ui_accept"])
	assert_eq(_title(), "APAGAR O SAVE?")
	# "Não" já vem marcado e volta sem apagar nada.
	_press([&"ui_accept"])
	assert_eq(_title(), "CAMPANHA")
	assert_eq(_chosen, [])
	_press([&"move_down", &"ui_accept", &"move_down", &"ui_accept", &"ui_accept"])
	assert_eq(_chosen, [&"binga", &"aventura"])
	assert_eq(GameState.saves.read(&"binga").data.room_id, &"room_1d", "a tela não apaga o save")


func test_unknown_room_or_mode_shows_a_warning() -> void:
	GameState.saves.write(SaveData.new(&"binga", &"aventura", &"room_9z", &"Start"))
	_press([&"ui_accept"])
	assert_eq(_title(), "SAVE COM DEFEITO")
	_press([&"ui_cancel"])
	GameState.saves.write(SaveData.new(&"binga", &"impossivel", &"room_1a", &"Start"))
	_press([&"ui_accept"])
	assert_eq(_title(), "SAVE COM DEFEITO")


func test_escape_returns_to_hero_choice() -> void:
	_press([&"ui_accept", &"ui_cancel", &"move_right", &"ui_accept", &"ui_accept"])
	assert_eq(_chosen[0], &"dodo")


func test_escape_on_hero_choice_returns_to_the_title() -> void:
	_screen.return_to_title = func() -> void: _chosen = ["início"]
	_press([&"ui_cancel"])
	assert_eq(_chosen, ["início"])


func test_texts_fit_their_space() -> void:
	for hero: HeroData in _screen.heroes:
		_assert_lines_fit(hero.tagline)
	for mode: ModeData in _screen.modes:
		_assert_lines_fit(mode.description)


func test_names_do_not_touch_the_side_column() -> void:
	var hero_class: Label = _screen.get_node("Screen/HeroClass")
	var side: Label = _screen.get_node("Screen/SideTitle")
	for i: int in HEROES.size():
		_press([&"move_right"])
		var row := Rect2(hero_class.position, Vector2(8 * hero_class.text.length(), 8))
		assert_lt(row.end.x, 480.0, hero_class.text)
		assert_false(row.intersects(Rect2(side.position, side.size)), hero_class.text)


# Fonte de 8 px em 220 px de largura: 27 letras por linha, em 2 linhas.
func _assert_lines_fit(text: String) -> void:
	var lines: PackedStringArray = text.split("\n")
	assert_lte(lines.size(), 2, text)
	for line: String in lines:
		assert_lte(line.length(), 27, line)


func test_each_hero_enters_the_map_alone(id: StringName = use_parameters(HEROES)) -> void:
	var hero: HeroData = load("res://data/heroes/%s.tres" % id)
	GameState.begin(hero, load("res://data/modes/aventura.tres") as ModeData)
	var room: Room = (load("res://scenes/world/room_1a.tscn") as PackedScene).instantiate()
	add_child_autofree(room)
	assert_eq(room.find_children("*", "Hero", true, false).size(), 1)
	assert_eq((room.hero.get_node("Sprite3D") as Sprite3D).texture, hero.walk_sheet)
	GameState.record_arrival("res://scenes/world/room_1d.tscn", &"FromLeft")
	var result := GameState.read_save(id)
	assert_eq(result.status, SaveResult.Status.OK)
	assert_eq(result.data.room_id, &"room_1d")


func test_the_hint_never_covers_an_option() -> void:
	var screen: HeroSelect = (load("res://scenes/ui/hero_select.tscn") as PackedScene).instantiate()
	add_child_autofree(screen)
	screen._save = SaveResult.new(SaveResult.Status.OK)
	for step: HeroSelect.Step in [HeroSelect.Step.CAMPAIGN, HeroSelect.Step.ERASE, HeroSelect.Step.MODE]:
		screen._go_to(step)
		var last: Label = screen._option_list.get_children().back()
		assert_gte(screen._hint.global_position.y, last.global_position.y + HeroSelect.OPTION_HEIGHT)
		assert_lt(screen._hint.global_position.y + 8.0, 260.0, "dentro da moldura")


func test_the_mode_description_stays_clear_of_the_hint() -> void:
	var screen: HeroSelect = (load("res://scenes/ui/hero_select.tscn") as PackedScene).instantiate()
	add_child_autofree(screen)
	screen._go_to(HeroSelect.Step.MODE)
	var font: Font = screen._hint.get_theme_font("font")
	var hint_width: float = font.get_string_size(screen._hint.text, HORIZONTAL_ALIGNMENT_LEFT, -1, 8).x
	var hint_left: float = screen._hint.position.x + (screen._hint.size.x - hint_width) / 2.0
	assert_gt(hint_left, screen._description.position.x + screen._description.size.x)


func test_finished_heroes_carry_the_badge() -> void:
	var record := EndingRecord.new()
	record.add(&"dodo", &"voltar")
	GameState.endings.write(record)
	var screen: HeroSelect = (load("res://scenes/ui/hero_select.tscn") as PackedScene).instantiate()
	add_child_autofree(screen)
	var finished: Array = screen.get_node("Screen/Columns").get_children().map(
		func(column: Control) -> bool:
			return column.get_children().any(func(part: Node) -> bool: return part is Label and part.text == HeroSelect.FINISHED)
	)
	assert_eq(finished, HEROES.map(func(id: StringName) -> bool: return id == &"dodo"))


func test_only_who_finished_the_queue_wears_the_crown() -> void:
	var record := ChallengeRecord.new()
	record.add(&"dodo", 80)
	GameState.challenges.write(record)
	var screen: HeroSelect = (load("res://scenes/ui/hero_select.tscn") as PackedScene).instantiate()
	add_child_autofree(screen)
	var crowned: Array[StringName] = []
	for i: int in screen.heroes.size():
		if screen._columns.get_child(i).get_children().any(func(part: Node) -> bool: return part is QueueMark):
			crowned.append(screen.heroes[i].id)
	assert_eq(crowned, [&"dodo"] as Array[StringName])
