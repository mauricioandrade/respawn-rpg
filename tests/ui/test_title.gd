extends GutTest
## Tela de início: o que aparece no menu e para onde cada linha leva.

const DIRECTORY: String = "user://test_title_saves"

var _chosen: Array = []


func before_each() -> void:
	GameState.saves = SaveRepository.new(DIRECTORY)
	_chosen = []


func after_each() -> void:
	if DirAccess.dir_exists_absolute(DIRECTORY):
		for file: String in DirAccess.get_files_at(DIRECTORY):
			DirAccess.remove_absolute(DIRECTORY.path_join(file))
		DirAccess.remove_absolute(DIRECTORY)
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)


func _open() -> TitleScreen:
	var screen: TitleScreen = (load("res://scenes/ui/title.tscn") as PackedScene).instantiate()
	screen.continue_campaign = func(hero: HeroData, mode: ModeData, save: SaveData) -> void:
		_chosen = [hero.id, mode.id, save.room_id]
	screen.choose_hero = func() -> void: _chosen = ["escolher"]
	screen.open_options = func() -> void: _chosen = ["opções"]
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
	assert_eq(_rows(screen), ["Novo jogo", "Opções", "Sair"])
	_press(screen, [&"ui_accept"])
	assert_eq(_chosen, ["escolher"])
	screen = _open()
	_press(screen, [&"move_down", &"ui_accept"])
	assert_eq(_chosen, ["opções"])
	_press(screen, [&"move_down", &"ui_accept"])
	assert_eq(_chosen, ["sair"], "depois das opções o menu ainda responde")


func test_continue_opens_the_latest_campaign() -> void:
	_save(&"binga", 2)
	await wait_seconds(1.1)
	_save(&"dodo", 4, &"historia")
	var screen := _open()
	assert_eq(_rows(screen), ["Continuar: Dodo, nível 4", "Novo jogo", "Opções", "Sair"])
	_press(screen, [&"ui_accept", &"ui_accept"])
	assert_eq(_chosen, [&"dodo", &"historia", &"room_1d"])


func test_broken_saves_are_not_offered() -> void:
	_save(&"binga", 2, &"impossivel")
	var file: FileAccess = FileAccess.open(GameState.saves.path_for(&"dodo"), FileAccess.WRITE)
	file.store_string("{")
	file.close()
	assert_eq(_rows(_open()), ["Novo jogo", "Opções", "Sair"])
