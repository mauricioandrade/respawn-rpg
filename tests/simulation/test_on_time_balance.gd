extends GutTest
## Quanto o No Ponto ajuda contra o Rei Demônio, em Aventura: ajuda quem acerta, sem decidir a luta sozinho.
## A tabela das cinco regiões está em docs/DIFICULDADE.md.

const FIGHTS: int = 300
const KING_TEST: GDScript = preload("res://tests/simulation/test_king_fight.gd")
## Golpes acertados na hora, e a média de vitórias dos nove heróis.
const CHANCES: Array[float] = [0.5, 1.0]
const EXPECTED: Array[float] = [59.0, 67.0]
const TOLERANCE: float = 5.0


func test_king_with_the_press_matches_the_document() -> void:
	var mode: ModeData = load("res://data/modes/aventura.tres")
	var king_test: GutTest = autofree(KING_TEST.new())
	var heroes: Array[HeroData] = []
	var starts: Array[ProgressSnapshot] = []
	var builds: Array[Array] = []
	var kings: Array[Array] = []
	for id: StringName in KING_TEST.HEROES:
		heroes.append(load("res://data/heroes/%s.tres" % id) as HeroData)
		starts.append(king_test._arrival(heroes[-1], id))
		var build: Array[StringName] = []
		build.assign(KING_TEST.PATH_TEST.LAST_BUILDS[id])
		builds.append(build)
		kings.append([[load("res://data/enemies/rei_%s.tres" % id)]] as Array[Array])
	for c: int in CHANCES.size():
		var simulator := BattleSimulator.new()
		simulator.uses_tree = true
		simulator.press_chance = CHANCES[c]
		var wins: Array[float] = []
		wins.resize(heroes.size())
		var simulate: Callable = func(i: int) -> void:
			wins[i] = simulator.run_path(
				heroes[i], mode, kings[i], FIGHTS, 700 + i, starts[i], [] as Array[SkillData], -1, builds[i], [0] as Array[int]
			)[0].x
		WorkerThreadPool.wait_for_group_task_completion(WorkerThreadPool.add_group_task(simulate, heroes.size()))
		var average: float = wins.reduce(func(sum: float, win: float) -> float: return sum + win, 0.0) / wins.size()
		gut.p("acerta %.0f%%: venceu %.0f%%  %s" % [CHANCES[c] * 100.0, average, wins])
		assert_almost_eq(average, EXPECTED[c], TOLERANCE)
