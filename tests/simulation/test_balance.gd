extends GutTest
## Compara a simulação com a tabela de docs/DIFICULDADE.md (chefe da região 1).

const FIGHTS: int = 4000
const POTIONS: int = 3
const TOLERANCE: float = 5.0
const HEROES: Array[StringName] = [&"dodo", &"binga", &"daniel", &"gustavo", &"serginho", &"rael", &"mauricio", &"anderson", &"pedro"]
const MODES: Array[StringName] = [&"historia", &"aventura", &"isekai_raiz"]
## Uma linha por herói, na ordem de HEROES.
const EXPECTED: Array[float] = [
	100.0, 87.0, 49.0,
	100.0, 89.0, 53.0,
	100.0, 80.0, 32.0,
	97.0, 86.0, 61.0,
	100.0, 89.0, 47.0,
	100.0, 92.0, 68.0,
	100.0, 89.0, 35.0,
	100.0, 83.0, 27.0,
	100.0, 83.0, 49.0,
]


func test_win_rates_match_the_document() -> void:
	var heroes: Array[HeroData] = []
	var modes: Array[ModeData] = []
	for id: StringName in HEROES:
		heroes.append(load("res://data/heroes/%s.tres" % id) as HeroData)
	for id: StringName in MODES:
		modes.append(load("res://data/modes/%s.tres" % id) as ModeData)
	var simulator := BattleSimulator.new()
	var boss: Array[EnemyData] = [load("res://data/enemies/javali_de_musgo.tres")]
	var results: Array[Vector3] = []
	results.resize(EXPECTED.size())
	# Uma tarefa por casa da tabela; cada uma só escreve na própria posição.
	var simulate: Callable = func(i: int) -> void:
		results[i] = simulator.run(heroes[i / 3], modes[i % 3], boss, POTIONS, FIGHTS, 1000 + i)
	var group: int = WorkerThreadPool.add_group_task(simulate, EXPECTED.size())
	WorkerThreadPool.wait_for_group_task_completion(group)
	assert_eq(EXPECTED.size(), HEROES.size() * MODES.size())
	for i: int in EXPECTED.size():
		var label: String = "%s / %s" % [HEROES[i / 3], MODES[i % 3]]
		gut.p("%s: %.1f%% em %.1f turnos (documento: %.0f%%)" % [label, results[i].x, results[i].y, EXPECTED[i]])
		assert_almost_eq(results[i].x, EXPECTED[i], TOLERANCE, label)


## Batalha comum: 2 a 4 turnos e no máximo 25% da vida perdida, em Aventura e sem poções.
## Lutas em grupo e um inimigo fraco podem sair um pouco da faixa de turnos.
func test_common_battles_are_short_and_cheap() -> void:
	var simulator := BattleSimulator.new()
	var mode: ModeData = load("res://data/modes/aventura.tres")
	var groups: Array[Array] = [["gosma_de_musgo"], ["lobo_cinzento"], ["corvo_ladrao", "gosma_de_musgo"]]
	for group: Array in groups:
		var enemies: Array[EnemyData] = []
		for id: String in group:
			enemies.append(load("res://data/enemies/%s.tres" % id) as EnemyData)
		for hero_id: StringName in HEROES:
			var hero: HeroData = load("res://data/heroes/%s.tres" % hero_id)
			var result: Vector3 = simulator.run(hero, mode, enemies, 0, 500, 21)
			var label: String = "%s / %s" % [hero_id, " + ".join(group)]
			gut.p("%s: %.0f%%, %.1f turnos, -%.0f%% de vida" % [label, result.x, result.y, result.z])
			assert_gt(result.x, 98.0, label)
			assert_between(result.y, 1.5, 4.5, label)
			assert_lte(result.z, 25.0, label)
