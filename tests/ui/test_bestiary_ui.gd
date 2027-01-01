extends GutTest
## Tela do livro de criaturas: os quadradinhos, a página e o que cada uma conta.

const DIRECTORY: String = "user://test_livro_tela"
const BOAR: int = 6

var _screen: BestiaryUI


func before_each() -> void:
	GameState.bestiary = BestiaryRepository.new(DIRECTORY + "/criaturas.json")
	GameState.endings = EndingRepository.new(DIRECTORY + "/finais.json")
	GameState.saves = SaveRepository.new(DIRECTORY)
	_screen = (load("res://scenes/ui/bestiary_ui.tscn") as PackedScene).instantiate()
	add_child_autofree(_screen)


func after_each() -> void:
	get_tree().paused = false
	GameState.bestiary = BestiaryRepository.new(GameState.BESTIARY_FILE)
	GameState.endings = EndingRepository.new(GameState.ENDINGS_FILE)
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)
	if DirAccess.dir_exists_absolute(DIRECTORY):
		for file: String in DirAccess.get_files_at(DIRECTORY):
			DirAccess.remove_absolute(DIRECTORY.path_join(file))
		DirAccess.remove_absolute(DIRECTORY)


func _press(action: StringName) -> void:
	var event := InputEventAction.new()
	event.action = action
	event.pressed = true
	if _screen._page.visible:
		_screen._unhandled_input(event)
	else:
		_screen._grid._unhandled_input(event)


func _write(fill: Callable) -> void:
	var record := BestiaryRecord.new()
	fill.call(record)
	GameState.bestiary.write(record)


func test_unknown_creatures_do_not_open() -> void:
	_screen.open()
	assert_true(get_tree().paused)
	assert_eq(_screen._count.text, "0 de 50")
	assert_eq(_screen._cover_name.text, "???")
	_press(&"ui_accept")
	assert_false(_screen._page.visible)
	_press(&"ui_cancel")
	assert_false(_screen.visible)
	assert_false(get_tree().paused)


func test_met_creature_shows_only_the_moves_seen() -> void:
	_write(func(record: BestiaryRecord) -> void:
		record.meet(&"javali_de_musgo")
		record.see_move(&"javali_de_musgo", &"investida")
	)
	_screen.open()
	_screen._grid.point_to(BOAR)
	assert_eq(_screen._cover_name.text, "Javali Flagelo")
	_press(&"ui_accept")
	assert_true(_screen._page.visible)
	assert_eq(_screen._description.text, BestiaryUI.LOCKED_TEXT)
	assert_eq(_screen._moves._moves.map(func(move: EnemyMoveData) -> String: return move.display_name), ["Investida"])
	for label: Label in [_screen._place, _screen._material, _screen._care, _screen._comment]:
		assert_eq(label.text, "", label.name)


func test_defeated_creature_shows_everything() -> void:
	_write(func(record: BestiaryRecord) -> void: record.defeat(&"javali_de_musgo"))
	_screen.open()
	assert_eq(_screen._count.text, "1 de 50")
	_screen._grid.point_to(BOAR)
	_press(&"ui_accept")
	assert_eq(_screen._place.text, "Mata, nível 5")
	assert_eq(_screen._moves._moves.size(), 3)
	assert_eq(_screen._material.text, "Deixa: Alma do Javali")
	assert_eq(_screen._care.text, BestiaryUI.SHELL_TEXTS[&"encharcado"])
	assert_string_starts_with(_screen._comment.text, "Binga: ")


func test_arrows_skip_the_unknown_and_come_back_to_the_same_square() -> void:
	_write(func(record: BestiaryRecord) -> void:
		record.defeat(&"gosma_de_musgo")
		record.meet(&"javali_de_musgo")
	)
	_screen.open()
	_press(&"ui_accept")
	assert_eq(_screen._name.text, "Lodo Devorador")
	_press(&"move_right")
	assert_eq(_screen._name.text, "Javali Flagelo")
	_press(&"move_right")
	assert_eq(_screen._name.text, "Lodo Devorador")
	_press(&"move_left")
	_press(&"ui_cancel")
	assert_true(_screen._cover.visible)
	assert_eq(_screen._cover_name.text, "Javali Flagelo")


func test_rival_appears_as_the_last_one_defeated() -> void:
	_write(func(record: BestiaryRecord) -> void:
		record.defeat(&"rival_dodo")
		record.defeat(&"rival_rael")
	)
	_screen.open()
	_screen._open_page(GameState.BESTIARY.pages.find_custom(func(page: BestiaryPageData) -> bool: return page.id == &"rival"))
	assert_eq(_screen._portrait._sheet, GameState.enemy_by_id(&"rival_rael").battle_sheet)


func test_long_move_lists_scroll_to_the_end() -> void:
	_write(func(record: BestiaryRecord) -> void: record.defeat(&"rei_binga"))
	_screen.open()
	_screen._open_page(GameState.BESTIARY.pages.size() - 1)
	var list: MoveList = _screen._moves
	assert_true(list.can_scroll())
	var names: Array = list._moves.map(func(move: EnemyMoveData) -> String: return move.display_name)
	for name: String in names:
		assert_eq(names.count(name), 1, name)
	_press(&"move_up")
	assert_eq(list._first, 0)
	for i: int in names.size() * 2:
		_press(&"move_down")
	assert_eq(list._first + list._rows(), names.size(), "o último golpe aparece")


func test_every_page_fits() -> void:
	_write(func(record: BestiaryRecord) -> void:
		for page: BestiaryPageData in GameState.BESTIARY.pages:
			for enemy: StringName in page.enemies():
				record.defeat(enemy)
	)
	_screen.open()
	assert_eq(_screen._count.text, "50 de 50")
	for i: int in GameState.BESTIARY.pages.size():
		var id: StringName = GameState.BESTIARY.pages[i].id
		_screen._open_page(i)
		assert_lte(_screen._description.get_line_count(), 4, id)
		assert_lte(_screen._material.get_line_count(), 2, id)
		assert_lte(_screen._comment.get_line_count(), 2, id)
		for label: Label in [_screen._name, _screen._place, _screen._care]:
			assert_lte(label.get_minimum_size().x, label.offset_right - label.offset_left, "%s de %s" % [label.name, id])
		var moves: Array[EnemyMoveData] = _screen._moves._moves
		assert_lte(_screen._help.get_minimum_size().x, 440.0, id)
		for move: EnemyMoveData in moves:
			assert_lte(_screen._moves.text_of(move).length() * 8.0 + 13.0, _screen._moves.size.x, move.id)
