extends GutTest
## Tela de início: o que aparece no menu e para onde cada linha leva.

const DIRECTORY: String = "user://test_title_saves"

var _chosen: Array = []


func before_each() -> void:
	GameState.saves = SaveRepository.new(DIRECTORY)
	GameState.endings = EndingRepository.new(DIRECTORY.path_join("finais.json"))
	GameState.bestiary = BestiaryRepository.new(DIRECTORY.path_join("criaturas.json"))
	_chosen = []


func after_each() -> void:
	if DirAccess.dir_exists_absolute(DIRECTORY):
		for file: String in DirAccess.get_files_at(DIRECTORY):
			DirAccess.remove_absolute(DIRECTORY.path_join(file))
		DirAccess.remove_absolute(DIRECTORY)
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)
	GameState.endings = EndingRepository.new(GameState.ENDINGS_FILE)
	GameState.bestiary = BestiaryRepository.new(GameState.BESTIARY_FILE)


func _open() -> TitleScreen:
	var screen: TitleScreen = (load("res://scenes/ui/title.tscn") as PackedScene).instantiate()
	screen.continue_campaign = func(hero: HeroData, mode: ModeData, save: SaveData) -> void:
		_chosen = [hero.id, mode.id, save.room_id]
	screen.choose_hero = func() -> void: _chosen = ["escolher"]
	screen.open_options = func() -> void: _chosen = ["opções"]
	screen.open_achievements = func() -> void: _chosen = ["conquistas"]
	screen.open_bestiary = func() -> void: _chosen = ["criaturas"]
	screen.show_true_ending = func() -> void: _chosen = ["final verdadeiro"]
	screen.quit = func() -> void: _chosen = ["sair"]
	add_child_autofree(screen)
	return screen


func _save(hero: StringName, level: int, mode: StringName = &"aventura") -> void:
	var progress := HeroProgress.new((load("res://data/heroes/%s.tres" % hero) as HeroData).battle, GameState.CONFIG)
	progress.level = level
	GameState.saves.write(SaveData.new(hero, mode, &"room_1d", &"FromLeft", progress.snapshot()))


func _rows(screen: TitleScreen) -> Array:
	return screen._list.get_children().map(func(label: Label) -> String: return label.text.substr(2))


func _press(screen: TitleScreen, actions: Array[StringName]) -> void:
	for action: StringName in actions:
		var event := InputEventAction.new()
		event.action = action
		event.pressed = true
		screen._list._unhandled_input(event)


func test_without_saves_only_a_new_game_or_quit() -> void:
	var screen := _open()
	assert_eq(_rows(screen), ["Novo jogo", "Conquistas", "Criaturas", "Opções", "Sair"])
	_press(screen, [&"ui_accept"])
	assert_eq(_chosen, ["escolher"])
	screen = _open()
	_press(screen, [&"move_down", &"ui_accept"])
	assert_eq(_chosen, ["conquistas"])
	_press(screen, [&"move_down", &"ui_accept"])
	assert_eq(_chosen, ["criaturas"])
	_press(screen, [&"move_down", &"ui_accept"])
	assert_eq(_chosen, ["opções"])
	_press(screen, [&"move_down", &"ui_accept"])
	assert_eq(_chosen, ["sair"], "depois das opções o menu ainda responde")


func test_continue_opens_the_latest_campaign() -> void:
	_save(&"binga", 2)
	await wait_seconds(1.1)
	_save(&"dodo", 4, &"historia")
	var screen := _open()
	assert_eq(_rows(screen), ["Continuar: Dodo, nível 4", "Novo jogo", "Conquistas", "Criaturas", "Opções", "Sair"])
	_press(screen, [&"ui_accept", &"ui_accept"])
	assert_eq(_chosen, [&"dodo", &"historia", &"room_1d"])


func test_old_campaigns_enter_the_book_before_a_new_one_erases_them() -> void:
	var hero: HeroData = load("res://data/heroes/binga.tres")
	var mode: ModeData = load("res://data/modes/aventura.tres")
	var progress := HeroProgress.new(hero.battle, GameState.CONFIG)
	progress.clear(&"1h_javali")
	GameState.saves.write(SaveData.new(&"binga", &"aventura", &"room_1d", &"FromLeft", progress.snapshot()))
	_open()
	GameState.begin(hero, mode)
	GameState.save()
	GameState.reset()
	assert_true(GameState.bestiary.read().has_defeated(&"javali_de_musgo"))


func test_broken_saves_are_not_offered() -> void:
	_save(&"binga", 2, &"impossivel")
	var file: FileAccess = FileAccess.open(GameState.saves.path_for(&"dodo"), FileAccess.WRITE)
	file.store_string("{")
	file.close()
	assert_eq(_rows(_open()), ["Novo jogo", "Conquistas", "Criaturas", "Opções", "Sair"])


func test_the_longest_name_fits_the_panel() -> void:
	_save(&"anderson", 20)
	var screen := _open()
	var menu: Control = screen.get_node("Screen/Menu")
	var list: RowList = menu.get_node("List")
	for row: Label in list.get_children():
		assert_lte(list.position.x + row.get_minimum_size().x, menu.size.x, row.text)
	assert_almost_eq(menu.position.x + menu.size.x / 2.0, 240.0, 1.0, "continua no meio da tela")


func test_true_ending_is_offered_after_the_nine() -> void:
	var record := EndingRecord.new()
	for hero: StringName in GameState.CONFIG.heroes_to_finish.slice(1):
		record.add(hero, &"voltar")
	GameState.endings.write(record)
	assert_does_not_have(_rows(_open()), "Final verdadeiro")
	record.add(GameState.CONFIG.heroes_to_finish[0], &"ficar")
	GameState.endings.write(record)
	_save(&"binga", 2)
	var screen := _open()
	assert_eq(_rows(screen), ["Continuar: Binga, nível 2", "Final verdadeiro", "Novo jogo", "Conquistas", "Criaturas", "Opções", "Sair"])
	var list: RowList = screen.get_node("Screen/Menu/List")
	assert_lte(list.position.y + RowList.ROW * _rows(screen).size(), (screen.get_node("Screen/Menu") as Control).size.y, "todas as linhas cabem no painel")
	_press(screen, [&"move_down", &"ui_accept"])
	assert_eq(_chosen, ["final verdadeiro"])


func test_the_storm_strikes_now_and_then_and_the_thunder_comes_later() -> void:
	var screen := _open()
	var storm: Storm = screen.get_node("Backdrop")
	storm.rng.seed = 7
	storm.set_process(false)
	assert_same(AudioBus.ambience, storm.rain)
	watch_signals(storm)
	var strikes: Array[float] = []
	var bolts: Array[int] = []
	var step: float = 0.05
	for i: int in 1200:
		storm._process(step)
		if get_signal_emit_count(storm, "struck") == strikes.size():
			continue
		assert_false(storm._thunder.playing, "o trovão vem depois do raio")
		strikes.append(i * step)
		assert_ne(storm._last_bolt, bolts.back() if not bolts.is_empty() else -1)
		bolts.append(storm._last_bolt)
		# O trovão da vez já tocou antes do próximo raio.
		for k: int in 40:
			storm._process(0.0 if k < 39 else storm.thunder_delay.y)
		assert_true(storm._thunder.playing)
		storm._thunder.stop()
	assert_between(strikes.size(), 7, 16)
	remove_child(screen)
	assert_null(AudioBus.ambience, "a chuva fica na tela de título")
	add_child(screen)
