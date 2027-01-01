extends GutTest
## Falas do caminho: o que o herói pensa na fogueira, os recados dos outros e a história do Cogu.

const SAVES: String = "user://test_small_talk"
const FAST: float = 20.0
const CAMPS: Array[String] = ["2e", "3e", "4e", "5f"]
const SHOPS: Array[String] = ["1f", "2e", "3e", "4e", "5f"]
const MESSAGES: Array[String] = ["1g", "2c", "3d", "4b"]
const LINE_LIMIT: int = 130


func before_each() -> void:
	GameState.saves = SaveRepository.new(SAVES)
	GameState.achievements = AchievementRepository.new(SAVES + "/conquistas.json")
	GameState.bestiary = BestiaryRepository.new(SAVES + "/criaturas.json")
	DirAccess.make_dir_recursive_absolute(SAVES)
	GameState.begin(load("res://data/heroes/binga.tres"), load("res://data/modes/aventura.tres"))


func after_each() -> void:
	Engine.time_scale = 1.0
	GameState.reset()
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)
	GameState.achievements = AchievementRepository.new(GameState.ACHIEVEMENTS_FILE)
	GameState.bestiary = BestiaryRepository.new(GameState.BESTIARY_FILE)
	for file: String in DirAccess.get_files_at(SAVES):
		DirAccess.remove_absolute(SAVES.path_join(file))
	DirAccess.remove_absolute(SAVES)


func _open(id: String) -> Room:
	var room: Room = WorldRooms.quiet("room_" + id)
	add_child_autofree(room)
	return room


func _press(node: Node) -> void:
	var event := InputEventAction.new()
	event.action = &"interact"
	event.pressed = true
	node.call("_unhandled_input", event)


## Passa tudo o que for dito até a condição valer.
func _talk_until(room: Room, is_done: Callable) -> void:
	var interface: DialogueUI = room.get_node("DialogueUI")
	Engine.time_scale = FAST
	for i: int in 2000:
		if is_done.call():
			break
		if interface.is_playing:
			_press(interface)
		await wait_process_frames(1)
	assert_true(is_done.call())


func _dialogue(id: String) -> DialogueData:
	return load("res://data/dialogues/%s.tres" % id)


func test_every_hero_has_a_line_everywhere() -> void:
	var ids: Array[String] = ["5j_pocao"]
	for camp: String in CAMPS:
		ids.append(camp + "_fogueira")
	for shop: String in SHOPS:
		ids.append(shop + "_cogu")
	for message: String in MESSAGES:
		ids.append(message + "_recado")
	for id: String in ids:
		var dialogue: DialogueData = _dialogue(id)
		for hero: StringName in WorldRooms.HEROES:
			assert_eq(dialogue.lines_for(hero).size(), dialogue.lines.size(), "%s, %s" % [id, hero])
			for line: DialogueLine in dialogue.lines_for(hero):
				assert_lte(line.text_for(hero).length(), LINE_LIMIT, line.text_for(hero))


## Só no primeiro descanso de cada fogueira.
func test_resting_brings_one_thought() -> void:
	for camp: String in CAMPS:
		var id := StringName(camp + "_fogueira")
		var room := _open(camp)
		for i: int in 2:
			(room.get_node("ExaminePoints/Fire") as ExaminePoint).used.emit()
			(room.find_child("CampfireMenu", true, false).get_node("Panel/List") as RowList).chosen.emit(CampfireMenu.Choice.REST)
			await _talk_until(room, func() -> bool: return GameState.progress.is_cleared(id) and not room.hero.is_busy())


func test_messages_can_be_read_again() -> void:
	for id: String in MESSAGES:
		var room := _open(id)
		var interface: DialogueUI = room.get_node("DialogueUI")
		for i: int in 2:
			(room.get_node("ExaminePoints/Message") as ExaminePoint).used.emit()
			assert_true(room.hero.is_busy(), id)
			await _talk_until(room, func() -> bool: return not interface.is_playing and not room.hero.is_busy())


func test_cogu_tells_each_part_once() -> void:
	for id: String in SHOPS:
		var room := _open(id)
		var shop: ShopUI = room.get_node("ShopUI")
		var point: ExaminePoint = room.get_node("ExaminePoints/Vendor")
		point.used.emit()
		assert_false(shop.visible, "primeiro a história")
		await _talk_until(room, func() -> bool: return shop.visible)
		assert_true(GameState.progress.is_cleared(StringName(id + "_cogu")))
		shop._close()
		await wait_process_frames(2)
		point.used.emit()
		assert_true(shop.visible, "agora direto na loja")
		shop._close()
		await wait_process_frames(2)


func test_cogu_greets_the_hero_and_never_repeats_himself() -> void:
	var talk: ShopTalk = load("res://data/shops/cogu.tres")
	for hero: StringName in WorldRooms.HEROES:
		assert_string_contains(talk.line_for_visit(0, hero, "Fulano"), "ah, é você")
	var said: Array[String] = []
	for visit: int in range(1, talk.greetings.size() * 2 + 1):
		var line: String = talk.line_for_visit(visit, &"binga", "Binga")
		assert_false("{" in line, line)
		assert_does_not_have(said, line)
		said.append(line)
	assert_string_contains(said[0], "Binga")


func test_cogu_explains_why_he_does_not_sell() -> void:
	GameState.progress.clear(&"1f_cogu")
	var room := _open("1f")
	var shop: ShopUI = room.get_node("ShopUI")
	var speech: Label = shop.get_node("Panel/Speech")
	var talk: ShopTalk = load("res://data/shops/cogu.tres")
	(room.get_node("ExaminePoints/Vendor") as ExaminePoint).used.emit()
	_press(shop)
	assert_eq(speech.text, talk.full_bag)
	GameState.progress.items.clear()
	GameState.progress.coins = 0
	shop._offers = shop._current_offers()
	_press(shop)
	assert_eq(speech.text, talk.no_coins)


func test_every_shop_line_fits() -> void:
	GameState.progress.clear(&"1f_cogu")
	var room := _open("1f")
	var shop: ShopUI = room.get_node("ShopUI")
	(room.get_node("ExaminePoints/Vendor") as ExaminePoint).used.emit()
	var speech: Label = shop.get_node("Panel/Speech")
	var talk: ShopTalk = load("res://data/shops/cogu.tres")
	var lines: Array[String] = talk.lines + talk.greetings + talk.thanks + ([talk.no_coins, talk.full_bag, talk.stitch_thanks] as Array[String])
	lines.append_array(talk.first_greetings.values())
	for line: String in lines:
		speech.text = line.format({"nome": "Mauricio Joker"})
		await wait_process_frames(1)
		assert_lte(speech.get_line_count(), 3, line)


func test_shop_visits_go_to_the_save() -> void:
	GameState.progress.shop_visits = 7
	var saved: Dictionary = JSON.parse_string(JSON.stringify(GameState.progress.snapshot().to_dictionary()))
	assert_eq(ProgressSnapshot.from_dictionary(saved).shop_visits, 7)
	saved.erase("shop_visits")
	assert_eq(ProgressSnapshot.from_dictionary(saved).shop_visits, 0)


func test_cogu_opens_the_coat_only_for_whoever_is_near() -> void:
	var room := _open("2e")
	var vendor: Vendor = room.get_node("Props/Vendor")
	for is_near: bool in [false, true]:
		room.hero.global_position = vendor.global_position + Vector3.LEFT * (1.5 if is_near else 9.0)
		vendor._process(0.0)
		vendor._process(1.0)
		assert_eq(vendor._sprite.frame in Vendor.SHOWING, is_near)
