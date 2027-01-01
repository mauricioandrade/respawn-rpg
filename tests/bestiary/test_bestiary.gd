extends GutTest
## O livro de criaturas: uma página para cada inimigo, e o que entra nele.

const DIRECTORY: String = "user://test_livro"
const FILE: String = DIRECTORY + "/criaturas.json"
const BOOK: Bestiary = preload("res://data/bestiary/livro.tres")
const ENEMIES: String = "res://data/enemies/"
const HEROES: Array[StringName] = [
	&"binga", &"dodo", &"daniel", &"gustavo", &"serginho", &"rael", &"mauricio", &"anderson", &"pedro",
]
const PAGES: int = 50
const PAGES_OF_ONE_CAMPAIGN: int = 42

var _record: BestiaryRecord


func before_each() -> void:
	_record = BestiaryRecord.new()
	GameState.achievements = AchievementRepository.new(DIRECTORY + "/conquistas.json")
	GameState.bestiary = BestiaryRepository.new(FILE)
	GameState.endings = EndingRepository.new(DIRECTORY + "/finais.json")
	GameState.saves = SaveRepository.new(DIRECTORY)


func after_each() -> void:
	GameState.reset()
	GameState.achievements = AchievementRepository.new(GameState.ACHIEVEMENTS_FILE)
	GameState.bestiary = BestiaryRepository.new(GameState.BESTIARY_FILE)
	GameState.endings = EndingRepository.new(GameState.ENDINGS_FILE)
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)
	if DirAccess.dir_exists_absolute(DIRECTORY):
		for file: String in DirAccess.get_files_at(DIRECTORY):
			DirAccess.remove_absolute(DIRECTORY.path_join(file))
		DirAccess.remove_absolute(DIRECTORY)


func _page(id: StringName) -> BestiaryPageData:
	return BOOK.pages[BOOK.pages.find_custom(func(page: BestiaryPageData) -> bool: return page.id == id)]


func _report(outcome: Battle.Outcome) -> BattleReport:
	var report := BattleReport.new()
	report.outcome = outcome
	report.enemy_ids = [&"javali_de_musgo"]
	report.moves_used = {&"javali_de_musgo": [&"presada"]}
	return report


func _begin(hero: String) -> void:
	GameState.begin(load("res://data/heroes/%s.tres" % hero), load("res://data/modes/aventura.tres"))


func test_every_enemy_has_one_page() -> void:
	assert_eq(BOOK.pages.size(), PAGES)
	var known: Array[StringName] = []
	for page: BestiaryPageData in BOOK.pages:
		assert_eq(page.resource_path.get_file().get_basename(), String(page.id))
		assert_not_null(page.icon, page.id)
		assert_ne(page.description, "", page.id)
		assert_ne(page.comment, "", page.id)
		assert_has(HEROES, page.commenter)
		assert_has(["Mata", "Academia", "Deserto", "Torre", "Castelo"], page.region)
		for id: StringName in page.enemies():
			assert_does_not_have(known, id)
			known.append(id)
			var enemy: EnemyData = load(ENEMIES + id + ".tres")
			assert_eq(enemy.id, id)
			assert_eq(enemy.display_name, page.display_name, id)
	for file: String in DirAccess.get_files_at(ENEMIES):
		assert_has(known, StringName(file.trim_suffix(".remap").get_basename()))


func test_each_general_is_signed_by_its_own_hero() -> void:
	for page: BestiaryPageData in BOOK.pages:
		if page.hero_enemies.size() == 1:
			assert_eq(page.hero_enemies.keys(), [page.commenter], page.id)


func test_every_fight_of_the_map_is_in_the_right_pages() -> void:
	var expected: Dictionary[StringName, Array] = {}
	for name: String in WorldRooms.HALF_SIZES:
		var room: Node = (load(WorldRooms.FOLDER + name + ".tscn") as PackedScene).instantiate()
		for node: Node in room.find_children("*", "", true, false):
			if node is Encounter:
				var encounter := node as Encounter
				for enemy: EnemyData in encounter.enemies + encounter.hero_enemies.values():
					var fights: Array = expected.get_or_add(enemy.id, [])
					if encounter.id not in fights:
						fights.append(encounter.id)
				for hero: StringName in encounter.hero_enemies:
					var id: StringName = encounter.hero_enemies[hero].id
					assert_true(BOOK.pages.any(func(page: BestiaryPageData) -> bool: return page.enemy_for(hero) == id), id)
		room.free()
	for page: BestiaryPageData in BOOK.pages:
		for id: StringName in page.enemies():
			var fights: Array = expected.get(id, [])
			fights.sort()
			var listed: Array = page.encounters.duplicate()
			listed.sort()
			assert_eq(listed, fights, id)
	for id: StringName in BOOK.finished_encounters:
		assert_true(BOOK.pages.any(func(page: BestiaryPageData) -> bool: return id in page.encounters), id)


func test_one_campaign_fills_all_but_the_other_generals() -> void:
	var cleared: Array[StringName] = []
	for page: BestiaryPageData in BOOK.pages:
		cleared.append_array(page.encounters)
	for hero: StringName in HEROES:
		var record := BestiaryRecord.new()
		assert_true(BOOK.fill_from(record, hero, cleared))
		assert_eq(BOOK.defeated_count(record), PAGES_OF_ONE_CAMPAIGN, hero)
		assert_false(BOOK.fill_from(record, hero, cleared), "a segunda vez não traz nada")


func test_a_lost_fight_shows_only_what_was_seen() -> void:
	_record.add_battle(_report(Battle.Outcome.DEFEAT))
	assert_true(_record.has_met(&"javali_de_musgo"))
	assert_false(_record.has_defeated(&"javali_de_musgo"))
	assert_true(_record.has_seen_move(&"javali_de_musgo", &"presada"))
	assert_false(_record.has_seen_move(&"javali_de_musgo", &"investida"))
	_record.add_battle(_report(Battle.Outcome.FLED))
	assert_false(_record.has_defeated(&"javali_de_musgo"), "fugir não é vencer")
	_record.add_battle(_report(Battle.Outcome.VICTORY))
	assert_true(_record.has_defeated(&"javali_de_musgo"))


func test_the_last_version_wins() -> void:
	_record.defeat(&"rival_binga")
	_record.defeat(&"rival_dodo")
	assert_eq(_record.last_defeated(_page(&"rival").enemies()), &"rival_dodo")
	_record.defeat(&"rival_binga")
	assert_eq(_record.last_defeated(_page(&"rival").enemies()), &"rival_binga")
	assert_eq(_record.last_defeated(_page(&"rei").enemies()), &"")


func test_battles_report_the_moves_used() -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = 1
	var hero: HeroBattleData = (load("res://data/heroes/dodo.tres") as HeroData).battle
	var boar: EnemyData = load("res://data/enemies/javali_de_musgo.tres")
	var battle := Battle.new(
		hero, {} as Dictionary[ItemData, int], [boar] as Array[EnemyData], load("res://data/modes/aventura.tres"),
		load("res://data/combat_config.tres"), rng
	)
	battle.start()
	assert_eq(BattleReport.of(battle).moves_used, {&"javali_de_musgo": []} as Dictionary[StringName, Array])
	battle.act(BattleAction.defend())
	while battle.turn == 1:
		battle.act(BattleAction.defend())
	assert_has(BattleReport.of(battle).moves_used[&"javali_de_musgo"], &"presada")


func test_all_moves_come_once_from_every_phase() -> void:
	for file: String in DirAccess.get_files_at(ENEMIES):
		var enemy: EnemyData = load(ENEMIES + file.trim_suffix(".remap"))
		var ids: Array = enemy.all_moves().map(func(move: EnemyMoveData) -> StringName: return move.id)
		assert_false(ids.is_empty(), file)
		for id: StringName in ids:
			assert_eq(ids.count(id), 1, "%s de %s" % [id, file])
		for phase: EnemyPhaseData in enemy.phases:
			for move: EnemyMoveData in phase.moves:
				assert_has(ids, move.id)


func test_game_keeps_the_fight_only_inside_a_campaign() -> void:
	GameState.judge_battle(_report(Battle.Outcome.DEFEAT))
	assert_false(FileAccess.file_exists(FILE))
	_begin("binga")
	GameState.judge_battle(_report(Battle.Outcome.DEFEAT))
	assert_true(GameState.bestiary.read().has_met(&"javali_de_musgo"))


func test_old_saves_fill_the_book() -> void:
	_begin("dodo")
	GameState.progress.clear(&"1h_javali")
	GameState.progress.clear(&"5h_general")
	GameState.saves.write(SaveData.new(&"dodo", &"aventura", &"room_1a", &"Start", GameState.progress.snapshot()))
	GameState.reset()
	var record: BestiaryRecord = GameState.open_bestiary()
	assert_true(record.has_defeated(&"javali_de_musgo"))
	assert_true(record.has_defeated(&"tarkrysio"))
	assert_false(record.has_defeated(&"seu_completa"), "o general do Binga é de outra campanha")
	assert_true(GameState.bestiary.read().has_defeated(&"tarkrysio"), "fica guardado")


func test_a_seen_ending_counts_even_without_the_save() -> void:
	var endings := EndingRecord.new()
	endings.add(&"rael", &"voltar")
	GameState.endings.write(endings)
	var record: BestiaryRecord = GameState.open_bestiary()
	assert_true(record.has_defeated(&"rei_rael"))
	assert_true(record.has_defeated(&"tokinho"))
	assert_false(record.has_defeated(&"dragao_da_reserva"), "quem é opcional não entra")


func test_file_goes_and_comes_back() -> void:
	_record.add_battle(_report(Battle.Outcome.DEFEAT))
	_record.defeat(&"gosma_de_musgo")
	assert_eq(GameState.bestiary.write(_record), OK)
	assert_eq(GameState.bestiary.read().to_dictionary(), _record.to_dictionary())


func test_broken_files_open_an_empty_book() -> void:
	DirAccess.make_dir_recursive_absolute(DIRECTORY)
	for content: String in ["", "[]", "{", '{"met": 3, "defeated": [1, null], "moves": {"a": 2, "b": [4]}}']:
		var file: FileAccess = FileAccess.open(FILE, FileAccess.WRITE)
		file.store_string(content)
		file.close()
		assert_eq(BOOK.defeated_count(GameState.bestiary.read()), 0, content)
