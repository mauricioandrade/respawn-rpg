extends GutTest
## A luta contra o Rei Demônio nos três modos: nível máximo, descansado na Antessala e com a última habilidade.
## A tabela está em docs/DIFICULDADE.md.

const FIGHTS: int = 400
const TOLERANCE: float = 7.0
const LEVEL: int = 20
const PATH_TEST: GDScript = preload("res://tests/simulation/test_region_five_path.gd")
const HEROES: Array[StringName] = [&"dodo", &"binga", &"daniel", &"gustavo", &"serginho", &"rael", &"mauricio", &"anderson", &"pedro"]
const MODES: Array[StringName] = [&"historia", &"aventura", &"isekai_raiz"]
## Uma linha por herói, na ordem de HEROES.
const EXPECTED: Array[float] = [
	98.0, 44.0, 29.0,
	97.0, 48.0, 8.0,
	98.0, 47.0, 26.0,
	91.0, 46.0, 33.0,
	98.0, 54.0, 43.0,
	100.0, 46.0, 13.0,
	100.0, 39.0, 20.0,
	99.0, 51.0, 12.0,
	100.0, 49.0, 28.0,
]
const FEWEST_TURNS: float = 13.0
const MOST_TURNS: float = 22.0


func test_king_matches_the_document() -> void:
	var simulator := BattleSimulator.new()
	simulator.uses_tree = true
	var heroes: Array[HeroData] = []
	var starts: Array[ProgressSnapshot] = []
	var builds: Array[Array] = []
	var kings: Array[Array] = []
	var modes: Array[ModeData] = []
	for id: StringName in HEROES:
		heroes.append(load("res://data/heroes/%s.tres" % id) as HeroData)
		starts.append(_arrival(heroes[-1], id))
		var build: Array[StringName] = []
		build.assign(PATH_TEST.LAST_BUILDS[id])
		builds.append(build)
		kings.append([[load("res://data/enemies/rei_%s.tres" % id)]] as Array[Array])
	for id: StringName in MODES:
		modes.append(load("res://data/modes/%s.tres" % id) as ModeData)
	var results: Array[Vector4] = []
	results.resize(EXPECTED.size())
	var simulate: Callable = func(i: int) -> void:
		results[i] = simulator.run_path(
			heroes[i / 3], modes[i % 3], kings[i / 3], FIGHTS, 300 + i, starts[i / 3],
			[] as Array[SkillData], -1, builds[i / 3], [0] as Array[int]
		)[0]
	WorkerThreadPool.wait_for_group_task_completion(WorkerThreadPool.add_group_task(simulate, results.size()))
	for i: int in results.size():
		var label: String = "%s / %s" % [HEROES[i / 3], MODES[i % 3]]
		gut.p("%s: venceu %.0f%%, %.1f turnos" % [label, results[i].x, results[i].y])
		assert_almost_eq(results[i].x, EXPECTED[i], TOLERANCE, label)
		if MODES[i % 3] == &"aventura":
			assert_between(results[i].y, FEWEST_TURNS, MOST_TURNS, label)


func _arrival(hero: HeroData, id: StringName) -> ProgressSnapshot:
	var start := ProgressSnapshot.new()
	start.level = LEVEL
	start.life = 999.0
	start.magic = 999.0
	start.items = {&"pocao": 3}
	for skill: SkillData in hero.battle.later_skills:
		start.skills.append(skill.id)
	for fusion: FusionData in hero.battle.fusions:
		start.skills.append(fusion.result.id)
	start.equipped.assign(PATH_TEST.LAST_BUILDS[id])
	return start
