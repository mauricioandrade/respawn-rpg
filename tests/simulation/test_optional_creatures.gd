extends GutTest
## As sete criaturas opcionais das regiões 1 a 4: golpe com limite e luta justa para quem volta no nível indicado.

const BLOW_LIMIT: float = 0.6
const LOWEST_WINS: float = 45.0
const FIGHTS: int = 100
const TWO: GDScript = preload("res://tests/simulation/test_region_two_path.gd")
const THREE: GDScript = preload("res://tests/simulation/test_region_three_path.gd")
const FOUR: GDScript = preload("res://tests/simulation/test_region_four_path.gd")
## Inimigo, nível em que dá para arriscar, nível de quem volta mais tarde e quantas lições já aprendeu até lá.
const CREATURES: Array[Array] = [
	["pedregulho_aposentado", 6, 8, 1],
	["apostila_faminta", 8, 10, 2],
	["fiscal_de_prova", 8, 10, 2],
	["borra_do_tanque", 11, 13, 3],
	["calango_turbinado", 11, 13, 3],
	["despachante_do_alem", 14, 16, 4],
	["ladrao_de_lembrancas", 14, 16, 4],
]


func test_no_blow_takes_more_than_the_limit(creature: Array = use_parameters(CREATURES)) -> void:
	var config: CombatConfig = load("res://data/combat_config.tres")
	var enemy: EnemyData = load("res://data/enemies/%s.tres" % creature[0])
	for id: StringName in TWO.HEROES:
		var hero: HeroData = load("res://data/heroes/%s.tres" % id)
		var progress := HeroProgress.new(hero.battle, load("res://data/campaign_config.tres"))
		progress.level = creature[1]
		for phase: EnemyPhaseData in enemy.phases:
			var rally: float = 1.0
			for move: EnemyMoveData in phase.moves:
				rally = maxf(rally, move.rally_multiplier)
			for move: EnemyMoveData in phase.moves:
				var blow: float = (move.power + 2.0 * move.power_per_use) * move.dry_multiplier * rally * config.max_variation
				blow *= enemy.attack / (enemy.attack + progress.stats.defense)
				assert_lte(blow / progress.stats.life, BLOW_LIMIT, "%s / %s" % [id, move.display_name])


func test_whoever_comes_back_later_has_a_fair_fight() -> void:
	var simulator := BattleSimulator.new()
	simulator.uses_tree = true
	var results: Array[float] = []
	results.resize(CREATURES.size() * TWO.HEROES.size())
	var job := func(index: int) -> void:
		var creature: Array = CREATURES[index / TWO.HEROES.size()]
		var hero: HeroData = load("res://data/heroes/%s.tres" % TWO.HEROES[index % TWO.HEROES.size()])
		results[index] = _wins(simulator, hero, creature, index)
	WorkerThreadPool.wait_for_group_task_completion(WorkerThreadPool.add_group_task(job, results.size()))
	for index: int in results.size():
		var label: String = "%s / %s" % [CREATURES[index / TWO.HEROES.size()][0], TWO.HEROES[index % TWO.HEROES.size()]]
		assert_gte(results[index], LOWEST_WINS, label)


func _wins(simulator: BattleSimulator, hero: HeroData, creature: Array, seed_value: int) -> float:
	var lessons: int = creature[3]
	var build: Array[StringName] = []
	build.assign(_builds(lessons)[hero.id])
	var start := ProgressSnapshot.new()
	start.level = creature[2]
	start.life = 999.0
	start.magic = 999.0
	start.items = {&"pocao": 3}
	for skill: SkillData in hero.battle.later_skills.slice(0, lessons):
		start.skills.append(skill.id)
	for fusion: FusionData in hero.battle.fusions:
		start.skills.append(fusion.result.id)
	start.equipped.assign(build)
	var path: Array[Array] = [[load("res://data/enemies/%s.tres" % creature[0])]]
	return simulator.run_path(
		hero, load("res://data/modes/aventura.tres"), path, FIGHTS, seed_value,
		start, [] as Array[SkillData], -1, build, [0] as Array[int]
	)[0].x


func _builds(lessons: int) -> Dictionary:
	match lessons:
		1: return TWO.BUILDS
		2: return THREE.BUILDS
		3: return FOUR.BUILDS
	return FOUR.ROUTE_BUILDS
