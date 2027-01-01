extends GutTest
## O livro de criaturas aberto na fogueira devolve o jogador ao menu dela.

const DIRECTORY: String = "user://test_fogueira_livro"


func before_each() -> void:
	GameState.achievements = AchievementRepository.new(DIRECTORY + "/conquistas.json")
	GameState.bestiary = BestiaryRepository.new(DIRECTORY + "/criaturas.json")
	GameState.endings = EndingRepository.new(DIRECTORY + "/finais.json")
	GameState.saves = SaveRepository.new(DIRECTORY)


func after_each() -> void:
	get_tree().paused = false
	GameState.reset()
	GameState.achievements = AchievementRepository.new(GameState.ACHIEVEMENTS_FILE)
	GameState.bestiary = BestiaryRepository.new(GameState.BESTIARY_FILE)
	GameState.endings = EndingRepository.new(GameState.ENDINGS_FILE)
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)
	if DirAccess.dir_exists_absolute(DIRECTORY):
		for file: String in DirAccess.get_files_at(DIRECTORY):
			DirAccess.remove_absolute(DIRECTORY.path_join(file))
		DirAccess.remove_absolute(DIRECTORY)


func test_book_opens_and_returns_to_the_menu() -> void:
	GameState.begin(load("res://data/heroes/binga.tres"), load("res://data/modes/aventura.tres"))
	var room: Room = (load("res://scenes/world/room_1f.tscn") as PackedScene).instantiate()
	add_child_autofree(room)
	await wait_physics_frames(2)
	var fire: Campfire = room.find_children("*", "Campfire", true, false)[0]
	fire.point.used.emit()
	assert_true(fire._menu.visible)
	fire._menu._close(CampfireMenu.Choice.CREATURES)
	assert_true(fire._bestiary.visible)
	assert_false(fire._menu.visible)
	assert_true(get_tree().paused)
	fire._bestiary.close()
	assert_false(get_tree().paused)
	assert_true(fire._menu.visible)
	assert_eq(fire._menu._choices[fire._menu._list.pointed_index()], CampfireMenu.Choice.CREATURES)
	fire._menu._close(CampfireMenu.Choice.LEAVE)
	assert_false(fire._menu.visible)
