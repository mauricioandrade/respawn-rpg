extends GutTest
## O mapa e os menus respondem com som ao que o jogador faz.

const FLOORS: Dictionary[String, String] = {
	"room_1b": "passo_grama", "room_2c": "passo_madeira", "room_2f": "passo_ladrilho",
	"room_3b": "passo_areia", "room_3h": "passo_metal",
}


func before_each() -> void:
	AudioBus._last_played.clear()
	watch_signals(AudioBus)


func after_each() -> void:
	Input.action_release("move_right")
	GameState.reset()


func _heard() -> Array:
	return range(get_signal_emit_count(AudioBus, "played")).map(
		func(i: int) -> String:
			var sound: AudioStream = get_signal_parameters(AudioBus, "played", i)[0]
			return sound.resource_path.get_file().get_basename()
	)


func _open(id: String) -> Room:
	var room: Room = WorldRooms.quiet(id)
	add_child_autofree(room)
	return room


func _press(node: Node, action: StringName) -> void:
	var event := InputEventAction.new()
	event.action = action
	event.pressed = true
	node.call("_unhandled_input", event)


func test_each_floor_has_its_own_step(id: String = use_parameters(FLOORS.keys())) -> void:
	var room := _open(id)
	await wait_physics_frames(20)
	assert_eq(_heard(), [], "parado, ele não faz barulho")
	var before: float = room.hero.global_position.x
	Input.action_press("move_right")
	await wait_physics_frames(40)
	assert_gt(room.hero.global_position.x, before)
	assert_has(_heard(), FLOORS[id])


func test_a_chest_and_a_campfire_are_heard() -> void:
	var room := _open("room_3d")
	(room.get_node("ExaminePoints/Chest") as ExaminePoint).used.emit()
	assert_has(_heard(), "bau")
	room = _open("room_3e")
	(room.get_node("ExaminePoints/Fire") as ExaminePoint).used.emit()
	await wait_process_frames(2)
	_press(room.find_child("CampfireMenu", true, false).get_node("Panel/List"), &"ui_accept")
	await wait_process_frames(2)
	assert_has(_heard(), "descanso")


func test_a_list_tells_moving_choosing_and_refusing_apart() -> void:
	var list := RowList.new()
	add_child_autofree(list)
	list.show_rows(["Pode", "Não pode"], [true, false])
	assert_eq(_heard(), [], "abrir a lista não faz barulho")
	_press(list, &"ui_accept")
	_press(list, &"move_down")
	_press(list, &"ui_accept")
	assert_eq(_heard(), ["confirma", "cursor", "negado"])


func test_each_region_has_its_own_song() -> void:
	for id: String in WorldRooms.HALF_SIZES:
		var room := _open(id)
		assert_eq(AudioBus.music, room.music)
		assert_eq(room.music.resource_path.get_file(), "regiao_%s.ogg" % id.substr(5, 1), id)
		room.free()


func test_each_place_has_its_own_background() -> void:
	var places: Dictionary[String, String] = {
		"room_1b": "floresta", "room_1i": "lago", "room_2a": "patio", "room_2c": "escola", "room_3b": "deserto", "room_3h": "refinaria",
		"room_3j": "tempestade", "room_4c": "torre", "room_5a": "lava", "room_5e": "castelo",
	}
	for id: String in WorldRooms.HALF_SIZES:
		var room := _open(id)
		assert_same(AudioBus.ambience, room.ambience, id)
		assert_true((room.ambience as AudioStreamOggVorbis).loop, id)
		if id.substr(5, 1) != "1":
			assert_ne(room.ambience.resource_path.get_file(), "floresta.ogg", id)
		if places.has(id):
			assert_eq(room.ambience.resource_path.get_file().get_basename(), places[id], id)
		room.free()


func test_the_background_follows_between_rooms_and_stops_in_a_fight() -> void:
	var room := _open("room_2c")
	await wait_seconds(0.4)
	var place: float = AudioBus._ambience_player.get_playback_position()
	room.free()
	_open("room_2d")
	await wait_seconds(0.2)
	assert_gt(AudioBus._ambience_player.get_playback_position(), place, "segue sem recomeçar")
	room = _open("room_2c")
	room.free()
	await wait_seconds(AudioBus.AMBIENCE_FADE + 0.3)
	assert_false(AudioBus._ambience_player.playing)


## O cenário da luta traz a música da região da sala.
func test_each_region_fights_to_its_own_song() -> void:
	var enemies: Array[EnemyData] = [load("res://data/enemies/lobo_cinzento.tres")]
	var heard: Dictionary[String, AudioStream] = {}
	for id: String in WorldRooms.HALF_SIZES:
		var room := _open(id)
		var stage: String = room.battle_stage
		var has_fights: bool = room.get_node("Encounters").get_child_count() > 0
		room.free()
		if not has_fights:
			continue
		if not heard.has(stage):
			GameState.battle = BattleRequest.new(enemies, "", Vector3.ZERO)
			var fight: Node = (load(stage) as PackedScene).instantiate()
			add_child(fight)
			heard[stage] = AudioBus.music
			fight.free()
		assert_eq(heard[stage].resource_path.get_file(), "batalha_%s.ogg" % id.substr(5, 1), id)
	assert_eq(heard.size(), 7, "todos os cenários de luta")


func test_a_boss_has_its_own_song() -> void:
	var enemies: Array[EnemyData] = [load("res://data/enemies/javali_de_musgo.tres")]
	GameState.battle = BattleRequest.new(enemies, "", Vector3.ZERO)
	add_child_autofree((load(BattleRequest.DEFAULT_STAGE) as PackedScene).instantiate())
	assert_eq(AudioBus.music, BattleScene.BOSS_MUSIC)


func test_the_rival_has_its_own_song() -> void:
	for hero: String in ["binga", "dodo", "daniel", "gustavo", "serginho", "rael", "mauricio", "anderson", "pedro"]:
		var rival: EnemyData = load("res://data/enemies/rival_%s.tres" % hero)
		assert_eq(rival.song().resource_path.get_file(), "rival.ogg", hero)


func test_the_shop_song_ends_with_the_shop_and_the_map_song_returns() -> void:
	var room := _open("room_2e")
	# A história dele já foi contada: a loja abre direto.
	var vendor: Vendor = room.get_node("Props/Vendor")
	GameState.progress.clear(vendor.story_id)
	await wait_seconds(0.5)
	vendor.point.used.emit()
	assert_same(AudioBus.music, Vendor.SHOP_MUSIC)
	var place: float = AudioBus._paused_at[room.music]
	var shop: ShopUI = room.get_node("ShopUI")
	assert_true(shop.visible)
	_press(shop, &"ui_cancel")
	await wait_process_frames(2)
	assert_false(shop.visible)
	assert_same(AudioBus.music, room.music)
	assert_between(AudioBus._music_player.get_playback_position(), place, place + 0.3)


func test_the_king_speaks_low_and_the_merchant_high() -> void:
	var king: SpeakerData = load("res://data/speakers/rei_demonio.tres")
	var merchant: SpeakerData = load("res://data/speakers/cogu.tres")
	assert_lt(king.letter_pitch, 0.7)
	assert_gt(merchant.letter_pitch, 1.4)
	var box: DialogueBox = (load("res://scenes/ui/dialogue_box.tscn") as PackedScene).instantiate()
	add_child_autofree(box)
	box.show_speaker(king, "Então me diz. O que falta para você ficar?")
	await wait_seconds(0.3)
	assert_has(_heard(), "letra_grossa")


## No mapa, no diálogo e no reflexo dele, o herói tem a mesma voz.
func test_every_hero_keeps_the_same_voice() -> void:
	var voices: Array[String] = []
	for id: String in ["binga", "dodo", "daniel", "gustavo", "serginho", "rael", "mauricio", "anderson", "pedro"]:
		var hero: HeroData = load("res://data/heroes/%s.tres" % id)
		var speaker: SpeakerData = load("res://data/speakers/%s.tres" % id)
		assert_same(hero.letter_sound, speaker.letter_sound, id)
		assert_eq(hero.letter_pitch, speaker.letter_pitch, id)
		var voice: String = "%s %s" % [hero.letter_sound.resource_path, hero.letter_pitch]
		assert_does_not_have(voices, voice, id)
		voices.append(voice)


func test_the_speech_balloon_pops() -> void:
	var balloon := SpeechBalloon.new()
	add_child_autofree(balloon)
	balloon.say("Próximo!", Vector2(240, 120))
	assert_eq(_heard(), ["balao"])
