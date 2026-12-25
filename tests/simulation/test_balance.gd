extends GutTest
## Compara a simulação com a tabela de docs/DIFICULDADE.md (chefe da região 1).

const FIGHTS: int = 4000
const TOLERANCE: float = 5.0
const HEROES: Array[StringName] = [&"dodo", &"binga", &"daniel"]
const MODES: Array[StringName] = [&"historia", &"aventura", &"isekai_raiz"]
const EXPECTED: Array[float] = [
	100.0, 88.0, 52.0,
	100.0, 76.0, 31.0,
	100.0, 75.0, 23.0,
]


func test_win_rates_match_the_document() -> void:
	var heroes: Array[HeroData] = []
	var modes: Array[ModeData] = []
	for id: StringName in HEROES:
		heroes.append(load("res://data/heroes/%s.tres" % id) as HeroData)
	for id: StringName in MODES:
		modes.append(load("res://data/modes/%s.tres" % id) as ModeData)
	var simulator := BattleSimulator.new()
	var results: Array[Vector2] = []
	results.resize(EXPECTED.size())
	# Uma tarefa por casa da tabela; cada uma só escreve na própria posição.
	var simulate: Callable = func(i: int) -> void:
		results[i] = simulator.run(heroes[i / 3], modes[i % 3], FIGHTS, 1000 + i)
	var group: int = WorkerThreadPool.add_group_task(simulate, EXPECTED.size())
	WorkerThreadPool.wait_for_group_task_completion(group)
	for i: int in EXPECTED.size():
		var label: String = "%s / %s" % [HEROES[i / 3], MODES[i % 3]]
		gut.p("%s: %.1f%% em %.1f turnos (documento: %.0f%%)" % [label, results[i].x, results[i].y, EXPECTED[i]])
		assert_almost_eq(results[i].x, EXPECTED[i], TOLERANCE, label)
