extends GutTest
## Cada herói com a própria lembrança contra o próprio general: ela ajuda, mas não ganha sozinha.

## Por ramo da árvore: a conta é a média dos três.
const FIGHTS: int = 140
const BRANCHES: int = 3
const LEVEL: int = 18
const POTIONS: int = 3
const RegionFive := preload("res://tests/simulation/test_region_five_path.gd")


func test_own_keepsake_helps_without_deciding_the_fight() -> void:
	var simulator := BattleSimulator.new()
	var mode: ModeData = load("res://data/modes/aventura.tres")
	var config: CampaignConfig = load("res://data/campaign_config.tres")
	var heroes: Array[HeroData] = []
	for keepsake: KeepsakeData in config.keepsakes:
		for carried: KeepsakeData in [null, keepsake]:
			for branch: int in BRANCHES:
				heroes.append(_hero(keepsake.owner, config, carried, branch))
	var results: Array[float] = []
	results.resize(heroes.size())
	var simulate: Callable = func(i: int) -> void:
		var general: Array[EnemyData] = [load("res://data/enemies/%s.tres" % RegionFive.GENERALS[heroes[i].id])]
		results[i] = simulator.run(heroes[i], mode, general, POTIONS, FIGHTS, 900 + i % (BRANCHES * 2) % BRANCHES + i / (BRANCHES * 2) * BRANCHES).x
	var group: int = WorkerThreadPool.add_group_task(simulate, heroes.size())
	WorkerThreadPool.wait_for_group_task_completion(group)
	for i: int in config.keepsakes.size():
		var keepsake: KeepsakeData = config.keepsakes[i]
		var before: float = _mean(results, i * 2)
		var after: float = _mean(results, i * 2 + 1)
		gut.p("%s, %s: de %.0f%% para %.0f%%" % [keepsake.owner, keepsake.display_name, before, after])
		assert_gt(after, before, keepsake.id)
		assert_lt(after, 95.0, keepsake.id)
		assert_lt(after - before, 28.0, keepsake.id)


func _mean(results: Array[float], index: int) -> float:
	var wins: Array[float] = results.slice(index * BRANCHES, (index + 1) * BRANCHES)
	return wins.reduce(func(total: float, win: float) -> float: return total + win, 0.0) / BRANCHES


func _hero(id: StringName, config: CampaignConfig, keepsake: KeepsakeData, branch: int) -> HeroData:
	var hero: HeroData = (load("res://data/heroes/%s.tres" % id) as HeroData).duplicate()
	var progress := HeroProgress.new(hero.battle, config)
	progress.level = LEVEL
	progress.carry(keepsake)
	var equipped: Array[SkillData] = BattleSimulator.equip_with_tree(progress, hero, RegionFive.LAST_BUILDS[id], branch)
	hero.battle = progress.stats.duplicate()
	hero.battle.skills = equipped
	return hero
