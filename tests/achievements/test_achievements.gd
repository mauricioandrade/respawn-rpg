extends GutTest
## Cada conquista sai só quando a condição dela acontece, e fica guardada fora das campanhas.

const DIRECTORY: String = "user://test_conquistas"
const FILE: String = DIRECTORY + "/conquistas.json"
const HEROES: Array[StringName] = [&"binga", &"dodo"]
const LIST: AchievementList = preload("res://data/achievements/lista.tres")

var _record: AchievementRecord
var _endings: EndingRecord


func before_each() -> void:
	_record = AchievementRecord.new()
	_endings = EndingRecord.new()
	GameState.achievements = AchievementRepository.new(FILE)
	GameState.bestiary = BestiaryRepository.new(DIRECTORY + "/criaturas.json")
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


func _facts(cleared: Array[StringName] = [], battle: BattleReport = null) -> AchievementFacts:
	var facts := AchievementFacts.new(_endings, _record, HEROES)
	facts.cleared = cleared
	facts.battle = battle
	return facts


func _earned(facts: AchievementFacts) -> Array:
	return LIST.unlock_met(facts).map(func(item: AchievementData) -> StringName: return item.id)


## Uma vitória comum: com item, com dano e com vida de sobra.
func _win() -> BattleReport:
	var report := BattleReport.new()
	report.outcome = Battle.Outcome.VICTORY
	report.items_used = 1
	report.damage_taken = 10.0
	report.life_ratio = 0.6
	return report


func test_the_list_is_complete() -> void:
	assert_eq(LIST.items.size(), 24)
	var ids: Array[StringName] = []
	for item: AchievementData in LIST.items:
		assert_does_not_have(ids, item.id)
		ids.append(item.id)
		assert_eq(item.resource_path.get_file().get_basename(), String(item.id))
		assert_ne(item.display_name, "")
		assert_ne(item.description, "")
		assert_eq(item.icon.get_size(), Vector2(24, 24), item.id)


## Uma luta com nome errado nunca daria a conquista.
func test_every_encounter_exists_in_the_map() -> void:
	var known: Array[String] = []
	for file: String in DirAccess.get_files_at("res://scenes/world"):
		if file.ends_with(".tscn"):
			known.append(FileAccess.get_file_as_string("res://scenes/world/" + file))
	# As lutas da mesa ficam nas fichas, e não na sala.
	for record: SwappedRecordData in (load("res://data/challenges/fichas.tres") as SwappedRecordList).items:
		known.append('&"%s"' % record.id)
	# Os lugares escondidos ficam nos dados deles, e a sala só aponta para lá.
	for file: String in DirAccess.get_files_at("res://data/places"):
		known.append('&"%s"' % (load("res://data/places/" + file) as HiddenPlaceData).id)
	for item: AchievementData in LIST.items:
		if item is ClearedAchievementData:
			assert_false((item as ClearedAchievementData).encounters.is_empty())
			for encounter: StringName in (item as ClearedAchievementData).encounters:
				assert_true(known.any(func(text: String) -> bool: return '&"%s"' % encounter in text), encounter)


func test_nothing_comes_for_free() -> void:
	assert_eq(_earned(_facts()), [])


func test_a_common_win_gives_only_the_first_one_and_only_once() -> void:
	assert_eq(_earned(_facts([], _win())), [&"bem_vindo"])
	assert_eq(_earned(_facts([], _win())), [])


func test_cleared_fights(params: Array = use_parameters([
	["diploma", ["2g_diretora"]], ["refinaria", ["3g_verme"]], ["espelho", ["4g_rival"]],
	["problema_pessoal", ["5h_general"]], ["o_que_ficou", ["1i_marmita", "2a_caderno", "3f_passagem", "4a_senha", "5e_carta"]], ["pode_ir", ["5j_rei"]], ["nao_cutuque", ["1d_dragao"]],
	["tres_contra_um", ["1i_hidra"]], ["peso_pesado", ["5a_fornalheiro", "5e_devorador", "5g_superintendente"]],
	["fora_do_expediente", ["1b_pedregulho", "2b_fiscal", "2c_apostila", "3a_calango", "3c_borra", "4a_despachante", "4b_ladrao"]],
])) -> void:
	var cleared: Array[StringName] = []
	for id: String in params[1]:
		assert_eq(_earned(_facts(cleared)), [], "falta %s" % id)
		cleared.append(StringName(id))
	assert_eq(_earned(_facts(cleared)), [StringName(params[0])])


func test_ways_of_winning() -> void:
	_record.unlock(&"bem_vindo")
	var clean := _win()
	clean.items_used = 0
	assert_eq(_earned(_facts([], clean)), [], "sem item, mas não era chefe")
	clean.had_boss = true
	assert_eq(_earned(_facts([], clean)), [&"sem_farmacia"])
	var close := _win()
	close.life_ratio = 0.05
	assert_eq(_earned(_facts([], close)), [], "5% ainda não é menos de 5%")
	close.life_ratio = 0.049
	assert_eq(_earned(_facts([], close)), [&"por_um_fio"])
	var untouched := _win()
	untouched.damage_taken = 0.0
	assert_eq(_earned(_facts([], untouched)), [&"nem_encostou"])
	var fire := _win()
	fire.burned_down = 1
	assert_eq(_earned(_facts([], fire)), [&"piromaniaco"])


func test_losing_counts_only_against_the_king() -> void:
	var lost := BattleReport.new()
	lost.outcome = Battle.Outcome.DEFEAT
	lost.life_ratio = 0.0
	lost.had_boss = true
	lost.enemy_ids = [&"javali_de_musgo"]
	assert_eq(_earned(_facts([], lost)), [])
	for hero: StringName in GameState.CONFIG.heroes_to_finish:
		_record = AchievementRecord.new()
		lost.enemy_ids = [StringName("rei_%s" % hero)]
		assert_eq(_earned(_facts([], lost)), [&"demitido"], hero)


func test_endings() -> void:
	_endings.add(&"binga", &"voltar")
	assert_eq(_earned(_facts()), [&"ultima_conducao"])
	_endings.add(&"dodo", &"ficar")
	assert_eq(_earned(_facts()), [&"fico_mais", &"escala_completa"])
	var facts := _facts()
	facts.finished_mode = &"aventura"
	assert_eq(_earned(facts), [])
	facts.finished_mode = &"isekai_raiz"
	assert_eq(_earned(facts), [&"hora_extra"])


func test_report_reads_a_real_battle() -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = 3
	var potion: ItemData = load("res://data/items/pocao.tres")
	var bag: Dictionary[ItemData, int] = {potion: 1}
	var enemies: Array[EnemyData] = [load("res://data/enemies/rei_binga.tres")]
	var battle := Battle.new(
		(load("res://data/heroes/binga.tres") as HeroData).battle, bag, enemies,
		load("res://data/modes/aventura.tres"), load("res://data/combat_config.tres"), rng
	)
	battle.start()
	battle.act(BattleAction.use_item(potion))
	while battle.outcome == Battle.Outcome.ONGOING:
		battle.act(BattleAction.use_skill(battle.hero.data.basic_attack, 0))
	var report := BattleReport.of(battle)
	assert_eq(report.outcome, Battle.Outcome.DEFEAT)
	assert_eq(report.enemy_ids, [&"rei_binga"] as Array[StringName])
	assert_true(report.had_boss)
	assert_eq(report.items_used, 1)
	assert_almost_eq(report.damage_taken, battle.hero.max_life, 0.01, "o golpe final só conta a vida que havia")
	assert_eq(report.life_ratio, 0.0)


func test_report_counts_who_fell_to_the_floor_fire() -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = 3
	var weak: EnemyData = (load("res://data/enemies/minotauro_perdido.tres") as EnemyData).duplicate()
	weak.life = 1.0
	var enemies: Array[EnemyData] = [weak]
	var bag: Dictionary[ItemData, int] = {}
	var battle := Battle.new(
		(load("res://data/heroes/binga.tres") as HeroData).battle, bag, enemies,
		load("res://data/modes/aventura.tres"), load("res://data/combat_config.tres"), rng
	)
	battle.start()
	battle.ground.apply(FloorData.Effect.SPILL)
	battle.act(BattleAction.light())
	battle.act(BattleAction.defend())
	var report := BattleReport.of(battle)
	assert_eq(report.outcome, Battle.Outcome.VICTORY)
	assert_eq(report.burned_down, 1)


func test_ten_flees_are_remembered_between_campaigns() -> void:
	watch_signals(GameState)
	var fled := BattleReport.new()
	fled.outcome = Battle.Outcome.FLED
	for i: int in 10:
		assert_signal_emit_count(GameState, "achievement_unlocked", 0)
		var hero: String = "binga" if i % 2 == 0 else "dodo"
		GameState.begin(load("res://data/heroes/%s.tres" % hero), load("res://data/modes/aventura.tres"))
		GameState.judge_battle(fled)
	assert_signal_emit_count(GameState, "achievement_unlocked", 1)
	assert_true(GameState.achievements.read().has(&"fujao"))


func test_without_a_campaign_nothing_is_saved() -> void:
	GameState.reset()
	GameState.judge_battle(_win())
	assert_false(FileAccess.file_exists(FILE))


func test_old_campaigns_earn_on_arrival() -> void:
	GameState.begin(load("res://data/heroes/binga.tres"), load("res://data/modes/aventura.tres"))
	GameState.progress.clear(&"1d_dragao")
	GameState.record_arrival("res://scenes/world/room_1a.tscn", &"Start")
	assert_true(GameState.achievements.read().has(&"nao_cutuque"))


func test_file_goes_and_comes_back() -> void:
	_record.unlock(&"diploma")
	_record.add_to(&"fugas")
	_record.add_to(&"fugas")
	assert_eq(GameState.achievements.write(_record), OK)
	var again: AchievementRecord = GameState.achievements.read()
	assert_true(again.has(&"diploma"))
	assert_false(again.has(&"fujao"))
	assert_eq(again.count(&"fugas"), 2)


func test_broken_file_reads_as_empty(content: String = use_parameters([
	"", "{", "[]", '{"unlocked": 3}', '{"unlocked": [1]}', '{"counts": []}', '{"counts": {"fugas": "dez"}}', '{"counts": {"fugas": -4}}',
])) -> void:
	DirAccess.make_dir_recursive_absolute(DIRECTORY)
	var file := FileAccess.open(FILE, FileAccess.WRITE)
	file.store_string(content)
	file.close()
	var record: AchievementRecord = GameState.achievements.read()
	assert_eq(LIST.unlocked_count(record), 0)
	assert_eq(record.count(&"fugas"), 0)
