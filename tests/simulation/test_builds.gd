extends GutTest
## Todas as builds que enchem os espaços, contra o Javali: nenhuma inútil, nenhuma fácil demais.

const FIGHTS: int = 1500
const HEROES: Array[StringName] = [&"dodo", &"binga", &"daniel", &"gustavo", &"serginho", &"rael", &"mauricio", &"anderson", &"pedro"]


func test_any_full_build_stays_in_range() -> void:
	var simulator := BattleSimulator.new()
	var limit: int = (load("res://data/campaign_config.tres") as CampaignConfig).equipped_limit
	var boss: Array[EnemyData] = [load("res://data/enemies/javali_de_musgo.tres")]
	var adventure: ModeData = load("res://data/modes/aventura.tres")
	var hardest: ModeData = load("res://data/modes/isekai_raiz.tres")
	var builds: Array[HeroData] = []
	for id: StringName in HEROES:
		builds.append_array(_full_builds(load("res://data/heroes/%s.tres" % id), limit))
	var results: Array[Vector2] = []
	results.resize(builds.size())
	var simulate: Callable = func(i: int) -> void:
		results[i] = Vector2(
			simulator.run(builds[i], adventure, boss, 3, FIGHTS, 300 + i).x,
			simulator.run(builds[i], hardest, boss, 3, FIGHTS, 600 + i).x
		)
	var group: int = WorkerThreadPool.add_group_task(simulate, builds.size())
	WorkerThreadPool.wait_for_group_task_completion(group)
	for i: int in builds.size():
		var names: Array = builds[i].battle.skills.map(func(skill: SkillData) -> String: return skill.display_name)
		var label: String = "%s / %s" % [builds[i].id, ", ".join(names)]
		gut.p("%s: %.0f%% em Aventura, %.0f%% em Isekai Raiz" % [label, results[i].x, results[i].y])
		assert_between(results[i].x, 74.0, 96.0, label)
		assert_between(results[i].y, 15.0, 75.0, label)


## Todas as combinações do que ele sabe até o Javali (só a primeira lição e a primeira fusão), sem deixar espaço vazio.
func _full_builds(hero: HeroData, limit: int) -> Array[HeroData]:
	var known: Array[SkillData] = hero.battle.skills + hero.battle.later_skills.slice(0, 1)
	for fusion: FusionData in hero.battle.fusions.slice(0, 1):
		known.append(fusion.result)
	var builds: Array[HeroData] = []
	for mask: int in 1 << known.size():
		var chosen: Array[SkillData] = []
		for i: int in known.size():
			if mask >> i & 1:
				chosen.append(known[i])
		if chosen.size() == mini(limit, known.size()):
			var copy: HeroData = hero.duplicate()
			copy.battle = hero.battle.duplicate()
			copy.battle.skills = chosen
			builds.append(copy)
	return builds
