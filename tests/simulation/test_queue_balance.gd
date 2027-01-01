extends GutTest
## Quantos terminam a Fila dos Vencidos em Aventura: sem forja nem lembrança, e com a arma forjada até o fim e a própria lembrança.

const TRIES: int = 150
const FULL_FORGE: int = 3
const BARE := Vector2(12.0, 56.0)
const FORGED := Vector2(28.0, 80.0)
const MOST_TURNS: float = 60.0


func test_the_queue_is_hard_and_possible_for_everyone() -> void:
	var mode: ModeData = load("res://data/modes/aventura.tres")
	var results: Array[Array] = []
	results.resize(WorldRooms.HEROES.size() * 2)
	var simulate := func(i: int) -> void:
		var hero: HeroData = load("res://data/heroes/%s.tres" % WorldRooms.HEROES[i / 2])
		results[i] = QueueSimulator.run(hero, mode, TRIES, 40 + i, FULL_FORGE * (i % 2))
	WorkerThreadPool.wait_for_group_task_completion(WorkerThreadPool.add_group_task(simulate, results.size()))
	for i: int in results.size():
		var limits: Vector2 = FORGED if i % 2 == 1 else BARE
		var label: String = "%s%s: %.0f%% em %.0f turnos" % [WorldRooms.HEROES[i / 2], " com forja" if i % 2 == 1 else "", results[i][5], results[i][6]]
		gut.p(label)
		assert_between(results[i][5], limits.x, limits.y, label)
		assert_lte(results[i][6], MOST_TURNS, label)
