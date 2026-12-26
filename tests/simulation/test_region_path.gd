extends GutTest
## O caminho da região 1, luta após luta, com o herói levando o que sobrou da anterior.

const COMMON_LOSS: float = 25.0
const ELITE_LOSS: float = 35.0
const FIGHTS: int = 600
const HEROES: Array[StringName] = [&"dodo", &"binga", &"daniel"]
const PATH: Array[Array] = [
	["gosma_de_musgo"],
	["corvo_ladrao"],
	["lobo_cinzento"],
	["corvo_ladrao", "gosma_de_musgo"],
	["lobo_cinzento"],
	["lobo_cinzento", "corvo_ladrao"],
	["javali_de_musgo"],
]


func test_path_stays_fair_until_the_boss() -> void:
	var path: Array[Array] = []
	for ids: Array in PATH:
		path.append(ids.map(func(id: String) -> EnemyData: return load("res://data/enemies/%s.tres" % id)))
	var mode: ModeData = load("res://data/modes/aventura.tres")
	var simulator := BattleSimulator.new()
	var heroes: Array[HeroData] = []
	for id: StringName in HEROES:
		heroes.append(load("res://data/heroes/%s.tres" % id) as HeroData)
	var results: Array[Array] = [[], [], []]
	var simulate: Callable = func(i: int) -> void:
		results[i] = simulator.run_path(heroes[i], mode, path, FIGHTS, 77 + i)
	var group: int = WorkerThreadPool.add_group_task(simulate, HEROES.size())
	WorkerThreadPool.wait_for_group_task_completion(group)
	for i: int in HEROES.size():
		var steps: Array = results[i]
		for step: int in PATH.size():
			var at: Vector4 = steps[step]
			var label: String = "%s / %d %s" % [HEROES[i], step + 1, " + ".join(PATH[step])]
			gut.p("%s: chegou e venceu %.0f%%, %.1f turnos, -%.0f%%, nível %.1f" % [label, at.x, at.y, at.z, at.w])
			if step < PATH.size() - 1:
				assert_gt(at.x, 95.0, label)
				# A última antes do chefe é a Prova, a luta de elite da região.
				assert_lte(at.z, ELITE_LOSS if step == PATH.size() - 2 else COMMON_LOSS, label)
		assert_eq((steps[-1] as Vector4).w, 5.0, "chega ao chefe no nível 5")
