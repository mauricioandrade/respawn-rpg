extends GutTest
## A mesa da 5I: fechada até o Rei cair, e depois disso lutas em que nada se perde e nada se ganha.

const SAVES: String = "user://test_mesa"
const KING: StringName = &"5j_rei"
const FAST: float = 20.0
const TIMEOUT: int = 6000

var _asked: Array[BattleRequest] = []
var _left: Array = []


func before_each() -> void:
	GameState.saves = SaveRepository.new(SAVES)
	GameState.achievements = AchievementRepository.new(SAVES + "/conquistas.json")
	GameState.bestiary = BestiaryRepository.new(SAVES + "/criaturas.json")
	GameState.challenges = ChallengeRepository.new(SAVES + "/desafios.json")
	DirAccess.make_dir_recursive_absolute(SAVES)
	_asked.clear()
	_left.clear()
	_begin(&"pedro")


func after_each() -> void:
	Engine.time_scale = 1.0
	GameState.reset()
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)
	GameState.achievements = AchievementRepository.new(GameState.ACHIEVEMENTS_FILE)
	GameState.bestiary = BestiaryRepository.new(GameState.BESTIARY_FILE)
	GameState.challenges = ChallengeRepository.new(GameState.CHALLENGES_FILE)
	for file: String in DirAccess.get_files_at(SAVES):
		DirAccess.remove_absolute(SAVES.path_join(file))
	DirAccess.remove_absolute(SAVES)


func _begin(hero: StringName, mode: String = "aventura") -> void:
	GameState.begin(load("res://data/heroes/%s.tres" % hero), load("res://data/modes/%s.tres" % mode))


func _open() -> Room:
	var room: Room = WorldRooms.quiet("room_5i")
	add_child_autofree(room)
	(room.get_node("Props/FilesTalk") as RecordTable).start_battle = func(request: BattleRequest) -> void: _asked.append(request)
	return room


func _screen(room: Room) -> SwappedRecordsUI:
	return room.get_node("SwappedRecordsUI")


func _use(room: Room) -> void:
	(room.get_node("ExaminePoints/Files") as ExaminePoint).used.emit()


## Confirma as falas até o fim e devolve quantas vezes apertou.
func _finish_talk(room: Room) -> int:
	var interface: DialogueUI = room.get_node("DialogueUI")
	await wait_process_frames(2)
	var event := InputEventAction.new()
	event.action = &"interact"
	event.pressed = true
	var presses: int = 0
	while interface.is_playing:
		interface.call("_unhandled_input", event)
		presses += 1
	await wait_process_frames(2)
	return presses


func _pick(room: Room, index: int) -> void:
	(_screen(room).get_node("Panel/List") as RowList).chosen.emit(index)


func test_the_table_only_talks_before_the_king() -> void:
	var room := _open()
	_use(room)
	assert_gt(await _finish_talk(room), 0)
	assert_false(_screen(room).visible)
	assert_true(GameState.progress.is_cleared(&"5i_cracha"))
	assert_false(room.hero.is_busy())


func test_after_the_king_the_narrator_speaks_once_on_arrival() -> void:
	GameState.progress.clear(KING)
	GameState.progress.clear(&"5i_chegada")
	var room := _open()
	assert_eq((room.get_node("ExaminePoints/Files") as ExaminePoint).action, "Abrir as fichas")
	room.begin_visit()
	assert_gt(await _finish_talk(room), 0)
	assert_false(room.hero.is_busy())
	room.begin_visit()
	assert_eq(await _finish_talk(room), 0, "só na primeira vez")


func test_choosing_a_record_talks_once_and_asks_for_the_fight() -> void:
	GameState.progress.clear(KING)
	GameState.progress.clear(&"5i_mesa")
	var room := _open()
	for time: int in 2:
		_use(room)
		await wait_process_frames(2)
		assert_true(_screen(room).visible)
		assert_true(room.hero.is_busy())
		_pick(room, 1)
		assert_eq(await _finish_talk(room) > 0, time == 0, "a conversa toca uma vez")
		assert_eq(_asked.size(), time + 1)
	assert_true(_asked[0].is_challenge)
	assert_eq(_asked[0].encounter_id, &"ficha_tarkrysio")
	assert_eq(_asked[0].enemies[0].id, &"tarkrysio")
	assert_eq(_asked[0].stage, room.battle_stage)


func test_closing_the_table_frees_the_hero() -> void:
	GameState.progress.clear(KING)
	GameState.progress.clear(&"5i_mesa")
	var room := _open()
	_use(room)
	await wait_process_frames(2)
	_pick(room, 9)
	await wait_process_frames(2)
	assert_false(_screen(room).visible)
	assert_false(room.hero.is_busy())
	assert_true(_asked.is_empty())


func test_coming_back_opens_the_table_at_the_same_record() -> void:
	GameState.progress.clear(KING)
	GameState.progress.clear(&"5i_mesa")
	var room := _open()
	var request := BattleRequest.new([load("res://data/enemies/hepson.tres")], "", Vector3.ZERO)
	request.encounter_id = &"ficha_hepson"
	room.resume_after_battle(request, Battle.Outcome.DEFEAT)
	await wait_process_frames(2)
	assert_false(_screen(room).visible, "as outras lutas não abrem a mesa")
	request.is_challenge = true
	room.resume_after_battle(request, Battle.Outcome.DEFEAT)
	await wait_process_frames(2)
	assert_true(_screen(room).visible)
	assert_eq((_screen(room).get_node("Panel/Name") as Label).text, "???")
	assert_eq((_screen(room).get_node("Panel/List") as RowList).pointed_index(), 7)


## Uma ficha escolhida com a tela ainda clareando não abriria a luta, e o herói ficaria preso.
func test_the_table_waits_for_the_room_to_appear() -> void:
	GameState.progress.clear(KING)
	GameState.progress.clear(&"5i_mesa")
	var room := _open()
	var request := BattleRequest.new([load("res://data/enemies/hepson.tres")], "", Vector3.ZERO)
	request.encounter_id = &"ficha_hepson"
	request.is_challenge = true
	SceneRouter._is_changing = true
	room.resume_after_battle(request, Battle.Outcome.DEFEAT)
	await wait_process_frames(3)
	assert_false(_screen(room).visible)
	assert_true(room.hero.is_busy())
	SceneRouter._is_changing = false
	SceneRouter._change_finished.emit()
	await wait_process_frames(2)
	assert_true(_screen(room).visible)


func test_the_book_recovers_the_wins_from_the_save() -> void:
	GameState.progress.clear(&"ficha_hepson")
	GameState.record_arrival(WorldRooms.path("room_5i"), &"Camp")
	assert_true(GameState.open_bestiary().has_defeated(&"hepson"))
	assert_false(GameState.open_bestiary().has_defeated(&"vraunelas"))


func test_the_table_closes_the_story_after_the_eighth() -> void:
	GameState.progress.clear(KING)
	GameState.progress.clear(&"5i_mesa")
	var request := BattleRequest.new([load("res://data/enemies/hepson.tres")], "", Vector3.ZERO)
	request.encounter_id = &"ficha_hepson"
	request.is_challenge = true
	for record: SwappedRecordData in (load("res://data/challenges/fichas.tres") as SwappedRecordList).open_to(&"pedro"):
		GameState.progress.clear(record.id)
	var room := _open()
	for time: int in 2:
		room.resume_after_battle(request, Battle.Outcome.VICTORY)
		assert_eq(await _finish_talk(room) > 0, time == 0)
		assert_true(_screen(room).visible)
		assert_eq((_screen(room).get_node("Panel/Count") as Label).text, "8 de 8")
		_pick(room, 9)
		await wait_process_frames(2)


## Ganhando ou perdendo, ele sai como entrou. O Tarkrysio leva moedas a cada golpe.
func test_nothing_is_lost_and_nothing_is_gained(params: Array = use_parameters([
	["aventura", false, 1.0, Battle.Outcome.VICTORY], ["aventura", false, 99999.0, Battle.Outcome.DEFEAT],
	["historia", true, 99999.0, Battle.Outcome.DEFEAT],
])) -> void:
	_begin(&"pedro", params[0])
	var progress: HeroProgress = GameState.progress
	progress.coins = 2000
	progress.acquire(GameState.CONFIG.gear[0])
	progress.eat(GameState.CONFIG.meals[0])
	progress.life = 11.0
	progress.magic = 3
	var before: Dictionary = _state(progress)
	var foe: EnemyData = (load("res://data/challenges/fichas/tarkrysio.tres") as SwappedRecordData).enemy_for(&"pedro")
	foe.life = params[2]
	GameState.battle = BattleRequest.new([foe], WorldRooms.path("room_5i"), Vector3.ZERO)
	GameState.battle.is_challenge = true
	# A segunda derrota do modo História também volta para a mesa.
	GameState.battle.is_retry = params[1]
	Engine.time_scale = FAST
	var scene: BattleScene = (load("res://scenes/battle/battle_castelo.tscn") as PackedScene).instantiate()
	scene.teaches = false
	scene.leave = func(outcome: Battle.Outcome) -> void: _left = [outcome]
	scene.leave_defeated = func() -> void: _left = ["fogueira"]
	add_child_autofree(scene)
	assert_eq(scene.battle.hero.life, scene.battle.hero.max_life, "entra inteiro")
	scene.battle.items.clear()
	scene.battle.spent_gear = GameState.CONFIG.gear[0]
	await _play(scene)
	assert_eq(_left, [params[3]])
	assert_eq(_state(progress), before)


func _state(progress: HeroProgress) -> Dictionary:
	var saved: ProgressSnapshot = progress.snapshot()
	return {
		"vida": saved.life, "magia": saved.magic, "moedas": saved.coins, "itens": saved.items, "nivel": saved.level,
		"experiencia": saved.experience, "marmita": saved.meal_fights, "venceu": saved.cleared,
		"pecas": saved.gear, "pecas gastas": saved.spent_gear,
	}


func _play(scene: BattleScene) -> void:
	var interface: BattleUI = scene.get_node("BattleUI")
	var event := InputEventAction.new()
	event.action = &"ui_accept"
	event.pressed = true
	for i: int in TIMEOUT:
		await get_tree().process_frame
		if not _left.is_empty():
			return
		if (interface.get_node("Screen/Ending") as Control).visible:
			interface.call("_unhandled_input", event)
		elif interface.menu.visible:
			interface.menu.call("_unhandled_input", event)


func test_the_wins_give_the_two_achievements() -> void:
	var list: AchievementList = load("res://data/achievements/lista.tres")
	var wins: Array[StringName] = []
	for record: SwappedRecordData in (load("res://data/challenges/fichas.tres") as SwappedRecordList).open_to(&"pedro"):
		wins.append(record.id)
		var facts := GameState.achievement_facts()
		facts.cleared = wins
		var earned: Array = list.items.filter(func(item: AchievementData) -> bool: return item.is_met(facts)).map(
			func(item: AchievementData) -> StringName: return item.id
		)
		assert_has(earned, &"conta_alheia")
		assert_eq(&"oito_riscados" in earned, wins.size() == 8)


## Nome comprido não passa por cima do retrato.
func test_every_owner_fits_in_the_list() -> void:
	for hero: StringName in [&"pedro", &"anderson"]:
		_begin(hero)
		GameState.progress.clear(KING)
		GameState.progress.clear(&"5i_mesa")
		var room := _open()
		_use(room)
		await wait_process_frames(2)
		var list: RowList = _screen(room).get_node("Panel/List")
		for label: Label in list.find_children("*", "Label", true, false):
			assert_lte(label.get_minimum_size().x, list.size.x, label.text)


func _queue_list(room: Room) -> RowList:
	return room.get_node("QueueUI/Panel/List")


func _open_queue() -> Room:
	GameState.progress.clear(KING)
	GameState.progress.clear(&"5i_mesa")
	var room := _open()
	_use(room)
	await wait_process_frames(2)
	_pick(room, 8)
	await wait_process_frames(2)
	assert_true((room.get_node("QueueUI") as QueueUI).visible)
	assert_true(_asked.is_empty())
	return room


func test_the_queue_goes_from_fight_to_fight_until_he_gives_up() -> void:
	var room: Room = await _open_queue()
	_queue_list(room).chosen.emit(0)
	await wait_process_frames(2)
	assert_eq(_asked.size(), 1)
	assert_eq(_asked[0].enemies[0].id, &"javali_de_musgo")
	_asked[0].run.wins = 1
	room.resume_after_battle(_asked[0], Battle.Outcome.VICTORY)
	await wait_process_frames(2)
	_queue_list(room).cancelled.emit()
	assert_true((room.get_node("QueueUI") as QueueUI).visible, "o Esc não desiste sozinho")
	assert_eq(_queue_list(room).pointed_index(), 1)
	_queue_list(room).chosen.emit(0)
	await wait_process_frames(2)
	assert_eq(_asked[1].enemies[0].id, &"diretora_espectral")
	assert_eq(_asked[1].run, _asked[0].run)
	room.resume_after_battle(_asked[1], Battle.Outcome.VICTORY)
	await wait_process_frames(2)
	_queue_list(room).chosen.emit(1)
	await wait_process_frames(2)
	assert_true(_screen(room).visible, "volta para a mesa")
	assert_eq(GameState.challenges.read().best_turns(&"pedro"), 0)


func test_losing_starts_the_queue_over() -> void:
	var room: Room = await _open_queue()
	_queue_list(room).chosen.emit(0)
	await wait_process_frames(2)
	_asked[0].run.wins = 4
	_asked[0].run.is_lost = true
	room.resume_after_battle(_asked[0], Battle.Outcome.DEFEAT)
	await wait_process_frames(2)
	assert_string_contains((room.get_node("QueueUI/Panel/Message") as Label).text, "Cariri")
	_queue_list(room).chosen.emit(0)
	await wait_process_frames(2)
	assert_eq(_asked[1].enemies[0].id, &"javali_de_musgo")
	assert_ne(_asked[1].run, _asked[0].run)


func test_finishing_keeps_the_best_and_gives_the_achievement() -> void:
	var room: Room = await _open_queue()
	_queue_list(room).chosen.emit(0)
	await wait_process_frames(2)
	for turns: int in [90, 80, 120]:
		_asked[0].run.wins = 6
		_asked[0].run.turns = turns
		GameState.finish_queue(turns)
		room.resume_after_battle(_asked[0], Battle.Outcome.VICTORY)
		await wait_process_frames(2)
		_queue_list(room).chosen.emit(0)
		await wait_process_frames(2)
		assert_eq((_screen(room).get_node("Panel/List") as RowList).pointed_index(), 9, "aponta a saída")
		_pick(room, 9)
		await wait_process_frames(2)
	assert_eq(GameState.challenges.read().best_turns(&"pedro"), 80)
	assert_true(GameState.achievements.read().has(&"fim_da_fila"))
	assert_eq(_asked.size(), 1, "fechar não luta de novo")


## Mesmo no modo História, que dá uma nova tentativa nas outras lutas.
func test_a_queue_fight_uses_only_the_copy(params: Array = use_parameters([[1.0, true], [99999.0, false]])) -> void:
	_begin(&"pedro", "historia")
	var before: Dictionary = _state(GameState.progress)
	var run := QueueRun.new(load("res://data/challenges/fila.tres"), GameState.hero, GameState.progress.snapshot(), GameState.CONFIG)
	run.progress.life = 40.0
	run.progress.magic = 7
	run.progress.coins = 123
	run.wins = 5
	var foe: EnemyData = run.next_enemy()
	foe.life = params[0]
	GameState.battle = BattleRequest.new([foe], WorldRooms.path("room_5i"), Vector3.ZERO)
	GameState.battle.is_challenge = true
	GameState.battle.run = run
	Engine.time_scale = FAST
	var scene: BattleScene = (load("res://scenes/battle/battle_castelo.tscn") as PackedScene).instantiate()
	scene.teaches = false
	scene.leave = func(outcome: Battle.Outcome) -> void: _left = [outcome]
	add_child_autofree(scene)
	assert_eq(scene.battle.hero.life, 40.0, "entra como saiu da luta anterior")
	assert_eq(scene.battle.hero.magic, 7)
	assert_eq(scene.battle.purse, 123)
	scene.battle.items.clear()
	await _play(scene)
	assert_eq(_left, [Battle.Outcome.VICTORY if params[1] else Battle.Outcome.DEFEAT])
	assert_eq(run.wins, 5 + int(params[1]))
	assert_eq(GameState.challenges.read().best_turns(&"pedro"), run.turns if params[1] else 0, "gravado ainda na luta")
	assert_eq(run.is_lost, not params[1])
	if params[1]:
		assert_true(run.progress.items.is_empty(), "o que gastou continua gasto")
	assert_eq(_state(GameState.progress), before)


func test_every_queue_text_fits() -> void:
	for hero: StringName in WorldRooms.HEROES:
		_begin(hero)
		var screen: QueueUI = (load("res://scenes/ui/queue_ui.tscn") as PackedScene).instantiate()
		add_child_autofree(screen)
		for wins: int in 7:
			for is_lost: bool in [false, true]:
				if is_lost and wins == 6:
					continue
				# A bolsa com um de cada.
				for item: ItemData in GameState.CONFIG.items:
					GameState.progress.items[item] = 1
				var run := QueueRun.new(load("res://data/challenges/fila.tres"), GameState.hero, GameState.progress.snapshot(), GameState.CONFIG)
				run.wins = wins
				run.is_lost = is_lost
				run.turns = 120
				screen.ask(run, 100)
				var lines: Dictionary[String, int] = {"Names": 6, "Status": 7, "Message": 2}
				for name: String in lines:
					var label: Label = screen.get_node("Panel/" + name)
					assert_lte(label.get_line_count(), lines[name], label.text)
					if name != "Message":
						assert_lte(label.get_minimum_size().x, 210.0, label.text)
				(screen.get_node("Panel/List") as RowList).chosen.emit(0)
