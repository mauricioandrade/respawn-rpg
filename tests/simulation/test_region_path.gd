extends GutTest
## O caminho da região 1, luta após luta, com o herói levando o que sobrou da anterior.

const COMMON_LOSS: float = 25.0
## A luta da rota é opcional e ensina uma habilidade: pode custar um pouco mais.
const ROUTE_LOSS: float = 30.0
const ELITE_LOSS: float = 35.0
## As duas de elite: o Lobo Alfa e o Minotauro, que fecha a saída das ruínas.
const ELITES: int = 2
const FIGHTS: int = 600
const HEROES: Array[StringName] = [&"dodo", &"binga", &"daniel", &"gustavo", &"serginho", &"rael", &"mauricio", &"anderson", &"pedro"]
const PATH: Array[Array] = [
	["gosma_de_musgo"],
	["corvo_ladrao"],
	["lobo_cinzento"],
	["corvo_ladrao", "gosma_de_musgo"],
	["lobo_cinzento"],
	["lobo_alfa"],
	["minotauro_perdido"],
	["javali_de_musgo"],
]
## Luta da sala exclusiva de cada herói, logo depois da encruzilhada.
const ROUTE_FIGHT: Dictionary[StringName, Array] = {
	&"dodo": ["gosma_de_musgo", "gosma_de_musgo"],
	&"binga": ["gosma_de_musgo", "gosma_de_musgo"],
	&"daniel": ["corvo_ladrao", "corvo_ladrao"],
	&"gustavo": ["corvo_ladrao", "corvo_ladrao"],
	&"serginho": ["gosma_de_musgo", "gosma_de_musgo"],
	&"rael": ["corvo_ladrao", "corvo_ladrao"],
	&"mauricio": ["gosma_de_musgo", "gosma_de_musgo"],
	&"anderson": ["gosma_de_musgo", "gosma_de_musgo"],
	&"pedro": ["corvo_ladrao", "corvo_ladrao"],
}
const CROSSROADS: int = 4
## Passagens fora da encruzilhada: a do Gustavo fica antes; as do salão em ruínas, depois.
const OTHER_ROUTES: Dictionary[StringName, int] = {&"gustavo": 3, &"anderson": 5, &"pedro": 5}


func test_path_stays_fair_until_the_boss(with_route: bool = use_parameters([false, true])) -> void:
	var mode: ModeData = load("res://data/modes/aventura.tres")
	var simulator := BattleSimulator.new()
	var heroes: Array[HeroData] = []
	var names: Array[Array] = []
	var paths: Array[Array] = []
	for id: StringName in HEROES:
		heroes.append(load("res://data/heroes/%s.tres" % id) as HeroData)
		var path_names: Array[Array] = PATH.duplicate()
		if with_route:
			path_names.insert(_route_step(id), ROUTE_FIGHT[id])
		names.append(path_names)
		paths.append(_load_path(path_names))
	var results: Array[Array] = []
	results.resize(HEROES.size())
	var simulate: Callable = func(i: int) -> void:
		results[i] = simulator.run_path(heroes[i], mode, paths[i], FIGHTS, 77 + i, null, [], -1, [], _camps(paths[i].size()))
	var group: int = WorkerThreadPool.add_group_task(simulate, HEROES.size())
	WorkerThreadPool.wait_for_group_task_completion(group)
	for i: int in HEROES.size():
		var steps: Array = results[i]
		var last: int = steps.size() - 1
		for step: int in steps.size():
			var at: Vector4 = steps[step]
			var label: String = "%s / %d %s" % [HEROES[i], step + 1, " + ".join(names[i][step])]
			gut.p("%s: chegou e venceu %.0f%%, %.1f turnos, -%.0f%%, nível %.1f" % [label, at.x, at.y, at.z, at.w])
			if step < last:
				assert_gt(at.x, 95.0, label)
				var limit: float = COMMON_LOSS
				if step >= last - ELITES:
					limit = ELITE_LOSS
				elif with_route and step == _route_step(HEROES[i]):
					limit = ROUTE_LOSS
				assert_lte(at.z, limit, label)
		assert_eq((steps[-1] as Vector4).w, 5.0, "chega ao chefe no nível 5")


## Descansa antes das ruínas, do Minotauro e do chefe. A fogueira fica uma sala antes.
func _camps(size: int) -> Array[int]:
	return [size - 4, size - 2, size - 1]


func _route_step(id: StringName) -> int:
	return OTHER_ROUTES.get(id, CROSSROADS)


func _load_path(path_names: Array[Array]) -> Array[Array]:
	var path: Array[Array] = []
	for ids: Array in path_names:
		path.append(ids.map(func(id: String) -> EnemyData: return load("res://data/enemies/%s.tres" % id)))
	return path
