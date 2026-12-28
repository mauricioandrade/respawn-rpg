extends GutTest
## Cada herói com a própria lembrança contra o próprio general: ela ajuda, mas não ganha sozinha.

const FIGHTS: int = 400
const LEVEL: int = 18
const POTIONS: int = 3
const RegionFive := preload("res://tests/simulation/test_region_five_path.gd")


func test_own_keepsake_helps_without_deciding_the_fight() -> void:
	var simulator := BattleSimulator.new()
	var mode: ModeData = load("res://data/modes/aventura.tres")
	var config: CampaignConfig = load("res://data/campaign_config.tres")
	var heroes: Array[HeroData] = []
	for keepsake: KeepsakeData in config.keepsakes:
		heroes.append(_hero(keepsake.owner, config, null))
		heroes.append(_hero(keepsake.owner, config, keepsake))
	var results: Array[float] = []
	results.resize(heroes.size())
	var simulate: Callable = func(i: int) -> void:
		var general: Array[EnemyData] = [load("res://data/enemies/%s.tres" % RegionFive.GENERALS[heroes[i].id])]
		results[i] = simulator.run(heroes[i], mode, general, POTIONS, FIGHTS, 900 + i / 2).x
	var group: int = WorkerThreadPool.add_group_task(simulate, heroes.size())
	WorkerThreadPool.wait_for_group_task_completion(group)
	for i: int in config.keepsakes.size():
		var keepsake: KeepsakeData = config.keepsakes[i]
		var before: float = results[i * 2]
		var after: float = results[i * 2 + 1]
		gut.p("%s, %s: de %.0f%% para %.0f%%" % [keepsake.owner, keepsake.display_name, before, after])
		assert_gt(after, before, keepsake.id)
		assert_lt(after, 95.0, keepsake.id)
		assert_lt(after - before, 28.0, keepsake.id)


func _hero(id: StringName, config: CampaignConfig, keepsake: KeepsakeData) -> HeroData:
	var hero: HeroData = (load("res://data/heroes/%s.tres" % id) as HeroData).duplicate()
	var progress := HeroProgress.new(hero.battle, config)
	progress.level = LEVEL
	progress.carry(keepsake)
	hero.battle = progress.stats.duplicate()
	var equipped: Array[SkillData] = []
	for skill: StringName in RegionFive.LAST_BUILDS[id]:
		equipped.append(load("res://data/skills/%s.tres" % skill))
	hero.battle.skills = equipped
	return hero
