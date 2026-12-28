extends GutTest
## Achar, liberar, levar e salvar as lembranças.

const DIRECTORY: String = "user://test_lembrancas"

var _config: CampaignConfig = load("res://data/campaign_config.tres")


func before_each() -> void:
	GameState.endings = EndingRepository.new(DIRECTORY + "/finais.json")
	GameState.begin(load("res://data/heroes/binga.tres"), load("res://data/modes/aventura.tres"))


func after_each() -> void:
	GameState.reset()
	GameState.endings = EndingRepository.new(GameState.ENDINGS_FILE)
	DirAccess.remove_absolute(DIRECTORY + "/finais.json")
	DirAccess.remove_absolute(DIRECTORY)


func _finish_with(hero_id: StringName) -> void:
	var record: EndingRecord = GameState.endings.read()
	record.add(hero_id, &"voltar")
	GameState.endings.write(record)


func test_every_hero_owns_one() -> void:
	var owners: Array = _config.keepsakes.map(func(keepsake: KeepsakeData) -> StringName: return keepsake.owner)
	assert_eq_deep(owners, Array(_config.heroes_to_finish))
	for keepsake: KeepsakeData in _config.keepsakes:
		assert_eq(_config.keepsake_by_id(keepsake.id), keepsake)
		assert_not_null(keepsake.icon, keepsake.id)


func test_own_keepsake_is_found_and_the_others_come_from_finishing() -> void:
	assert_true(GameState.open_keepsakes().is_empty())
	_finish_with(&"binga")
	assert_true(GameState.open_keepsakes().is_empty(), "a própria ainda precisa ser achada")
	_finish_with(&"rael")
	assert_eq(GameState.open_keepsakes().map(func(open: KeepsakeData) -> StringName: return open.owner), [&"rael"])
	GameState.progress.clear(GameState.KEEPSAKE_FOUND)
	assert_eq(GameState.open_keepsakes().size(), 2)


func test_leaving_the_bottle_behind_takes_the_extra_life() -> void:
	var progress: HeroProgress = GameState.progress
	var full: float = progress.stats.life
	progress.carry(_config.keepsake_by_id(&"garrafa_de_whey"))
	assert_gt(progress.stats.life, full)
	assert_eq(progress.life, full, "trocar não cura")
	progress.recover(1.0)
	progress.carry(null)
	assert_eq(progress.life, full)


func test_carried_keepsake_goes_to_the_save() -> void:
	GameState.progress.carry(_config.keepsake_by_id(&"garrafa_de_whey"))
	GameState.progress.recover(1.0)
	var saved: Dictionary = JSON.parse_string(JSON.stringify(GameState.progress.snapshot().to_dictionary()))
	var other := HeroProgress.new(GameState.hero.battle, _config)
	other.restore(ProgressSnapshot.from_dictionary(saved))
	assert_eq(other.keepsake, GameState.progress.keepsake)
	assert_eq(other.life, GameState.progress.life)
	saved.erase("keepsake")
	other.restore(ProgressSnapshot.from_dictionary(saved))
	assert_null(other.keepsake, "save de antes das lembranças")
	saved["keepsake"] = "nao_existe_mais"
	other.restore(ProgressSnapshot.from_dictionary(saved))
	assert_null(other.keepsake)
	saved["keepsake"] = 3.0
	assert_null(ProgressSnapshot.from_dictionary(saved))
