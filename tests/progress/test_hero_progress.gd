extends GutTest
## Nível, recompensa e o que passa de uma batalha para a outra.

var _config: CampaignConfig = load("res://data/campaign_config.tres")
var _combat: CombatConfig = load("res://data/combat_config.tres")
var _potion: ItemData = load("res://data/items/pocao.tres")
var _mode: ModeData = load("res://data/modes/aventura.tres")
var _binga: HeroBattleData = (load("res://data/heroes/binga.tres") as HeroData).battle
var _progress: HeroProgress


func before_each() -> void:
	_progress = HeroProgress.new(_binga, _config)


func _enemy(experience: int, level: int = 1, coins: int = 5) -> EnemyData:
	var enemy: EnemyData = (load("res://data/enemies/gosma_de_musgo.tres") as EnemyData).duplicate()
	enemy.experience = experience
	enemy.level = level
	enemy.coins = coins
	return enemy


func _battle(enemies: Array[EnemyData]) -> Battle:
	var battle := Battle.new(
		_progress.stats, _progress.items, enemies, _mode, _combat, RandomNumberGenerator.new()
	)
	battle.hero.enter_with(_progress.life, _progress.magic)
	return battle


func test_reference_level_has_the_documented_stats() -> void:
	var saved := ProgressSnapshot.new()
	saved.level = _config.reference_level
	_progress.restore(saved)
	assert_eq(_progress.stats.life, _binga.life)
	assert_eq(_progress.stats.magic, _binga.magic)
	assert_eq(_progress.stats.attack, _binga.attack)
	assert_eq(_progress.stats.defense, _binga.defense)


func test_first_level_is_weaker_and_starts_full() -> void:
	assert_lt(_progress.stats.life, _binga.life)
	assert_eq(_progress.life, _progress.stats.life)
	assert_eq(_progress.items[_potion], _config.starting_items[_potion])


func test_win_adds_experience_and_coins() -> void:
	var reward := _progress.win(_battle([_enemy(5), _enemy(6)]))
	assert_eq(reward.experience, 11)
	assert_eq(_progress.experience, 11)
	assert_eq(_progress.coins, _config.starting_coins + 10)
	assert_eq(reward.new_level, 0)


func test_level_up_carries_the_rest_and_heals() -> void:
	_progress.life = 10.0
	var needed: int = _config.experience_needed[0] + _config.experience_needed[1]
	var reward := _progress.win(_battle([_enemy(needed + 3)]))
	assert_eq(reward.new_level, 3)
	assert_eq(_progress.experience, 3)
	assert_eq(_progress.life, _progress.stats.life)
	assert_eq(_progress.magic, _progress.stats.magic)


func test_max_level_gains_only_coins() -> void:
	_progress.win(_battle([_enemy(9999)]))
	assert_eq(_progress.level, _config.max_level())
	var reward := _progress.win(_battle([_enemy(50, 5)]))
	assert_eq(reward.experience, 0)
	assert_eq(reward.coins, 5)
	assert_eq(_progress.experience, 0)


func test_weak_enemies_give_less_experience() -> void:
	var enemy := _enemy(40, 1)
	assert_eq(_config.experience_from(enemy, 1), 40)
	assert_eq(_config.experience_from(enemy, 1 + _config.level_gap), 40)
	assert_eq(_config.experience_from(enemy, 2 + _config.level_gap), roundi(40 * _config.gap_multiplier))


func test_win_keeps_wounds_and_used_potions() -> void:
	var battle := _battle([_enemy(1)])
	battle.hero.life = 20.0
	battle.items[_potion] = 1
	_progress.win(battle)
	assert_almost_eq(_progress.life, 20.0 + _progress.stats.life * _config.victory_life_ratio, 0.01)
	assert_eq(_progress.items[_potion], 1)


func test_extra_life_of_a_retry_does_not_stay() -> void:
	var battle := _battle([_enemy(1)])
	battle.hero.life = 500.0
	_progress.keep_from(battle)
	assert_eq(_progress.life, _progress.stats.life)


func test_recover_never_takes_life_away() -> void:
	_progress.recover(0.7)
	assert_eq(_progress.life, _progress.stats.life)
	_progress.life = 1.0
	_progress.recover(0.5)
	assert_almost_eq(_progress.life, _progress.stats.life * 0.5, 0.01)


func test_learns_only_what_the_hero_can_learn() -> void:
	var known: int = _progress.stats.skills.size()
	_progress.learn(load("res://data/skills/lag.tres"))
	assert_eq(_progress.stats.skills.size(), known)
	_progress.learn(load("res://data/skills/poca.tres"))
	_progress.learn(load("res://data/skills/poca.tres"))
	assert_eq(_progress.stats.skills.size(), known + 1)


func test_snapshot_restores_everything() -> void:
	_progress.win(_battle([_enemy(33)]))
	_progress.learn(load("res://data/skills/poca.tres"))
	_progress.clear(&"1a_gosma")
	_progress.camp = &"room_1f"
	_progress.life = 12.0
	_progress.magic = 7
	var other := HeroProgress.new(_binga, _config)
	other.restore(_progress.snapshot())
	assert_eq_deep(other.snapshot().to_dictionary(), _progress.snapshot().to_dictionary())
	assert_true(other.is_cleared(&"1a_gosma"))
	assert_eq(other.stats.skills, _progress.stats.skills)


func test_restore_ignores_what_no_longer_exists() -> void:
	var saved := ProgressSnapshot.new()
	saved.level = 999
	saved.life = 9999.0
	saved.items = {&"espada_lendaria": 1}
	saved.skills = [&"voar"]
	_progress.restore(saved)
	assert_eq(_progress.level, _config.max_level())
	assert_eq(_progress.life, _progress.stats.life)
	assert_eq(_progress.items.size(), 0)
	assert_eq(_progress.stats.skills, _binga.skills)


func test_shop_takes_coins_and_never_sells_on_credit() -> void:
	_progress.items.clear()
	_progress.coins = _potion.price * 2 - 1
	_progress.buy(_potion)
	_progress.buy(_potion)
	assert_eq(_progress.items[_potion], 1)
	assert_eq(_progress.coins, _potion.price - 1)
	assert_false(_progress.can_buy(_potion))


func test_bag_has_a_limit_even_with_coins_left() -> void:
	_progress.items.clear()
	_progress.coins = _potion.price * 10
	for i: int in _potion.max_carried + 2:
		_progress.buy(_potion)
	assert_eq(_progress.items[_potion], _potion.max_carried)
	assert_eq(_progress.coins, _potion.price * (10 - _potion.max_carried))


func test_new_skill_is_equipped_while_there_is_room() -> void:
	_progress.learn(load("res://data/skills/poca.tres"))
	assert_true(_progress.is_build_full())
	var fusion: FusionData = _binga.fusions[0]
	assert_true(_progress.can_fuse(fusion))
	_progress.fuse(fusion)
	assert_true(fusion.first in _progress.known_skills() and fusion.second in _progress.known_skills())
	assert_true(fusion.result in _progress.known_skills())
	assert_false(_progress.is_equipped(fusion.result), "não cabe mais")
	assert_eq(_progress.open_fusions(), [_binga.fusions[1]] as Array[FusionData])


func test_fusion_needs_both_skills() -> void:
	var known: int = _progress.known_skills().size()
	assert_false(_progress.can_fuse(_binga.fusions[0]))
	_progress.fuse(_binga.fusions[0])
	assert_eq(_progress.known_skills().size(), known)


func test_build_respects_the_limit_and_never_empties() -> void:
	_progress.learn(load("res://data/skills/poca.tres"))
	_progress.fuse(_binga.fusions[0])
	var result: SkillData = _binga.fusions[0].result
	_progress.toggle(result)
	assert_false(_progress.is_equipped(result))
	_progress.toggle(_binga.skills[0])
	_progress.toggle(result)
	assert_true(result in _progress.stats.skills)
	assert_eq(_progress.stats.skills.size(), _config.equipped_limit)
	for skill: SkillData in _progress.known_skills():
		if _progress.is_equipped(skill):
			_progress.toggle(skill)
	assert_eq(_progress.stats.skills.size(), 1)


func test_build_and_fusion_survive_the_save() -> void:
	_progress.learn(load("res://data/skills/poca.tres"))
	_progress.fuse(_binga.fusions[0])
	_progress.toggle(_binga.skills[0])
	_progress.toggle(_binga.fusions[0].result)
	var saved: Variant = JSON.parse_string(JSON.stringify(_progress.snapshot().to_dictionary()))
	var other := HeroProgress.new(_binga, _config)
	other.restore(ProgressSnapshot.from_dictionary(saved))
	assert_eq(other.stats.skills, _progress.stats.skills)
	assert_eq(other.known_skills(), _progress.known_skills())


func test_save_from_before_builds_keeps_every_skill() -> void:
	_progress.learn(load("res://data/skills/poca.tres"))
	var saved: Dictionary = JSON.parse_string(JSON.stringify(_progress.snapshot().to_dictionary()))
	saved.erase("equipped")
	var other := HeroProgress.new(_binga, _config)
	other.restore(ProgressSnapshot.from_dictionary(saved))
	assert_eq(other.stats.skills, _progress.stats.skills)
	saved["equipped"] = [7]
	assert_null(ProgressSnapshot.from_dictionary(saved))
