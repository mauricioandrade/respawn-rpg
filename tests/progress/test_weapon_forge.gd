extends GutTest
## A forja: material das lutas, os três caminhos, a têmpera, a troca e o save.

const FIRST: Array[StringName] = [&"1b_gosma", &"1c_corvo", &"1c_lobo", &"1g_lobo"]
const SECOND: Array[StringName] = [&"2b_inspetor", &"2c_repetentes", &"2c_inspetor", &"2f_mumia"]
const THIRD: Array[StringName] = [&"3b_minhoca", &"3c_besouro", &"3c_diabrete", &"3f_boi"]

var _config: CampaignConfig = load("res://data/campaign_config.tres")
var _base: HeroBattleData = (load("res://data/heroes/mauricio.tres") as HeroData).battle
var _progress: HeroProgress
var _forge: WeaponForge
var _fury: WeaponPathData
var _guard: WeaponPathData
var _craft: WeaponPathData


func before_each() -> void:
	_progress = HeroProgress.new(_base, _config)
	_forge = _progress.forge
	_fury = _base.weapon_paths[0]
	_guard = _base.weapon_paths[1]
	_craft = _base.weapon_paths[2]


func _win(fights: Array[StringName]) -> void:
	for id: StringName in fights:
		_progress.clear(id)


func _reload(change: Callable = func(_saved: Dictionary) -> void: pass) -> HeroProgress:
	var saved: Dictionary = JSON.parse_string(JSON.stringify(_progress.snapshot().to_dictionary()))
	change.call(saved)
	var other := HeroProgress.new(_base, _config)
	other.restore(ProgressSnapshot.from_dictionary(saved))
	return other


func test_first_forge_needs_the_material_and_spends_it() -> void:
	var leather: MaterialData = _config.forge.steps[0].material
	_win(FIRST.slice(1))
	assert_eq(_forge.amount_of(leather), 3)
	assert_false(_forge.can_forge(_fury))
	_forge.forge(_fury)
	assert_null(_forge.path, "sem material, nada muda")
	_win(FIRST)
	_forge.forge(_fury)
	assert_eq(_forge.level, 1)
	assert_eq(_forge.amount_of(leather), 0)
	assert_eq(_progress.stats.weapon, _fury.levels[0])


func test_later_forges_stay_on_the_path_until_the_last() -> void:
	_win(FIRST + SECOND + THIRD)
	_forge.forge(_fury)
	assert_false(_forge.can_forge(_guard), "o caminho já foi escolhido")
	_forge.forge(_fury)
	_forge.forge(_fury)
	assert_eq(_progress.stats.weapon, _fury.levels[2])
	assert_null(_forge.next_step())
	assert_false(_forge.can_forge(_fury))


func test_craft_needs_the_boss_soul() -> void:
	_win(FIRST)
	assert_false(_forge.can_forge(_craft))
	_win([&"1h_javali"])
	var magic: int = _progress.stats.magic
	_forge.forge(_craft)
	assert_eq(_forge.amount_of(_config.forge.steps[0].soul), 0)
	assert_eq(_progress.stats.magic, magic + _craft.levels[0].magic_change)
	assert_lte(_progress.magic, _progress.stats.magic)


func test_tempering_spends_a_relic_once_and_lasts() -> void:
	_win(FIRST + SECOND)
	_forge.forge(_guard)
	assert_false(_forge.can_temper(), "sem relíquia")
	_win([&"1g_minotauro", &"2b_fiscal"])
	assert_eq(_forge.relics(), 2)
	_forge.temper()
	assert_eq(_forge.relics(), 1)
	assert_false(_forge.can_temper(), "uma vez por arma")
	_forge.forge(_guard)
	assert_eq(_progress.stats.weapon, _guard.tempered[1])


func test_switching_keeps_the_level_and_loses_the_temper() -> void:
	_win(FIRST + SECOND)
	_win([&"1g_minotauro", &"2b_fiscal", &"2c_apostila", &"1h_javali"])
	_forge.forge(_craft)
	_forge.temper()
	_forge.switch_to(_fury)
	assert_eq(_progress.stats.weapon, _fury.levels[0])
	assert_eq(_forge.amount_of(_config.forge.steps[0].soul), 1, "a alma volta")
	_forge.forge(_fury)
	assert_false(_forge.can_switch(_craft), "falta a alma do segundo nível")
	_win([&"2g_diretora"])
	_forge.switch_to(_craft)
	assert_eq(_progress.stats.weapon, _craft.levels[1])
	assert_eq(_forge.relics(), 0)


func test_save_keeps_the_weapon() -> void:
	_win(FIRST + ([&"1g_minotauro", &"2b_fiscal"] as Array[StringName]))
	_forge.forge(_guard)
	_forge.temper()
	var other: HeroProgress = _reload()
	assert_eq(other.stats.weapon, _guard.tempered[0])
	assert_eq(other.forge.relics(), 1)
	assert_eq(other.forge.amount_of(_config.forge.steps[0].material), 0)
	other.clear(&"1e_gosmas_mauricio")
	assert_eq(other.forge.amount_of(_config.forge.steps[0].material), 1, "a luta nova conta depois de carregar")


func test_save_from_before_the_forge_arrives_with_the_material() -> void:
	_win(FIRST)
	var other: HeroProgress = _reload(func(saved: Dictionary) -> void:
		for key: String in ["weapon_path", "weapon_level", "is_weapon_tempered", "spent_relics"]:
			assert_true(saved.erase(key))
	)
	assert_null(other.stats.weapon)
	assert_true(other.forge.can_forge(_fury))


func test_unknown_path_gives_the_plain_weapon_back() -> void:
	_win(FIRST)
	_forge.forge(_fury)
	var other: HeroProgress = _reload(func(saved: Dictionary) -> void: saved["weapon_path"] = "sumiu")
	assert_null(other.stats.weapon)
	assert_eq(other.forge.amount_of(_config.forge.steps[0].material), 4)


func test_broken_forge_fields_are_refused() -> void:
	var saved: Dictionary = JSON.parse_string(JSON.stringify(_progress.snapshot().to_dictionary()))
	for wrong: Dictionary in [{"weapon_level": -1.0}, {"weapon_path": 3.0}, {"is_weapon_tempered": 1.0}, {"spent_relics": "2"}]:
		assert_null(ProgressSnapshot.from_dictionary(saved.merged(wrong, true)), str(wrong))


func test_every_hero_has_three_complete_paths() -> void:
	var steps: int = _config.forge.steps.size()
	for id: StringName in _config.heroes_to_finish:
		var paths: Array[WeaponPathData] = (load("res://data/heroes/%s.tres" % id) as HeroData).battle.weapon_paths
		assert_eq(paths.size(), 3, id)
		assert_eq(paths.filter(func(path: WeaponPathData) -> bool: return path.needs_souls).size(), 1, id)
		for path: WeaponPathData in paths:
			assert_true(path.id.begins_with(id), path.id)
			for list: Array[WeaponData] in [path.levels, path.tempered]:
				assert_eq(list.size(), steps, path.id)
				for level: WeaponData in list:
					assert_ne(level.gain, "", path.id)
					assert_ne(level.price, "", path.id)
