extends GutTest
## Tela de conquistas e o aviso que aparece durante o jogo.

const DIRECTORY: String = "user://test_conquistas_tela"

var _screen: AchievementsUI


func before_each() -> void:
	GameState.achievements = AchievementRepository.new(DIRECTORY + "/conquistas.json")
	GameState.bestiary = BestiaryRepository.new(DIRECTORY + "/criaturas.json")
	GameState.endings = EndingRepository.new(DIRECTORY + "/finais.json")
	_screen = (load("res://scenes/ui/achievements_ui.tscn") as PackedScene).instantiate()
	add_child_autofree(_screen)


func after_each() -> void:
	get_tree().paused = false
	GameState.achievements = AchievementRepository.new(GameState.ACHIEVEMENTS_FILE)
	GameState.bestiary = BestiaryRepository.new(GameState.BESTIARY_FILE)
	GameState.endings = EndingRepository.new(GameState.ENDINGS_FILE)
	if DirAccess.dir_exists_absolute(DIRECTORY):
		for file: String in DirAccess.get_files_at(DIRECTORY):
			DirAccess.remove_absolute(DIRECTORY.path_join(file))
		DirAccess.remove_absolute(DIRECTORY)


func _press(action: StringName) -> void:
	var event := InputEventAction.new()
	event.action = action
	event.pressed = true
	(_screen.get_node("Panel/Grid") as IconGrid)._unhandled_input(event)


func _text(label: String) -> String:
	return (_screen.get_node("Panel/" + label) as Label).text


func test_shows_what_was_earned_and_hides_secrets() -> void:
	var record := AchievementRecord.new()
	record.unlock(&"bem_vindo")
	GameState.achievements.write(record)
	_screen.open()
	assert_true(get_tree().paused)
	assert_eq(_text("Count"), "1 de 24")
	assert_eq(_text("Name"), "Primeiro Sangue")
	_press(&"move_left")
	assert_eq(_text("Name"), "O Que Ficou no Caminho")
	_press(&"move_left")
	_press(&"move_left")
	_press(&"move_left")
	_press(&"move_left")
	assert_eq(_text("Name"), "???")
	assert_eq(_text("Details"), AchievementsUI.SECRET_TEXT)
	_press(&"move_up")
	assert_eq(_text("Name"), "Além da Provação")
	_press(&"move_left")
	assert_eq(_text("Progress"), "0 de 9")
	_press(&"ui_cancel")
	assert_false(_screen.visible)
	assert_false(get_tree().paused)


func test_old_endings_count_when_the_screen_opens() -> void:
	var endings := EndingRecord.new()
	endings.add(&"binga", &"voltar")
	GameState.endings.write(endings)
	_screen.open()
	assert_eq(_text("Count"), "1 de 24")


func test_every_text_fits() -> void:
	_screen.open()
	var details: Label = _screen.get_node("Panel/Details")
	var title: Label = _screen.get_node("Panel/Name")
	for item: AchievementData in GameState.ACHIEVEMENTS.items:
		details.text = item.description
		title.text = item.display_name
		assert_lte(details.get_line_count(), 3, item.id)
		assert_lte(title.get_minimum_size().x, 286.0, item.id)


func test_notices_wait_for_each_other() -> void:
	await wait_until(func() -> bool: return not AchievementNotice.visible, 10.0)
	Engine.time_scale = 20.0
	var items: Array[AchievementData] = GameState.ACHIEVEMENTS.items
	var label: Label = AchievementNotice.get_node("Panel/Name")
	AchievementNotice.announce(items[0])
	AchievementNotice.announce(items[1])
	assert_true(AchievementNotice.visible)
	assert_eq(label.text, items[0].display_name)
	assert_true(await wait_until(func() -> bool: return label.text == items[1].display_name, 60.0))
	assert_true(await wait_until(func() -> bool: return not AchievementNotice.visible, 60.0))
	Engine.time_scale = 1.0
