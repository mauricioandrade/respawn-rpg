extends GutTest
## O caminho da região 2 nos três modos, com cada herói chegando como sai da região 1.
## A tabela do chefe está em docs/DIFICULDADE.md.

const COMMON_LOSS: float = 25.0
const ELITE_LOSS: float = 35.0
const TOLERANCE: float = 7.0
const FIGHTS: int = 500
const ARRIVAL_LEVEL: int = 6
const HEROES: Array[StringName] = [&"dodo", &"binga", &"daniel", &"gustavo", &"serginho", &"rael", &"mauricio", &"anderson", &"pedro"]
const MODES: Array[StringName] = [&"historia", &"aventura", &"isekai_raiz"]
const PATH: Array[Array] = [
	["inspetor_de_osso"],
	["repetente", "repetente"],
	["inspetor_de_osso", "repetente"],
	["mumia_da_enfermaria", "repetente"],
	["carnical_da_cantina"],
	["diretora_espectral"],
]
## Vitória contra a Diretora. Uma linha por herói, na ordem de HEROES.
const EXPECTED: Array[float] = [
	100.0, 95.0, 76.0,
	99.0, 86.0, 61.0,
	100.0, 77.0, 24.0,
	98.0, 80.0, 65.0,
	100.0, 85.0, 35.0,
	100.0, 56.0, 22.0,
	100.0, 97.0, 52.0,
	99.0, 94.0, 67.0,
	100.0, 97.0, 91.0,
]


func test_path_and_boss_match_the_document() -> void:
	var simulator := BattleSimulator.new()
	var path: Array[Array] = []
	for ids: Array in PATH:
		path.append(ids.map(func(id: String) -> EnemyData: return load("res://data/enemies/%s.tres" % id)))
	var heroes: Array[HeroData] = []
	var modes: Array[ModeData] = []
	var starts: Array[ProgressSnapshot] = []
	for id: StringName in HEROES:
		heroes.append(load("res://data/heroes/%s.tres" % id) as HeroData)
		starts.append(_arrival(heroes[-1]))
	for id: StringName in MODES:
		modes.append(load("res://data/modes/%s.tres" % id) as ModeData)
	var results: Array[Array] = []
	results.resize(EXPECTED.size())
	var simulate: Callable = func(i: int) -> void:
		results[i] = simulator.run_path(heroes[i / 3], modes[i % 3], path, FIGHTS, 40 + i, starts[i / 3])
	var group: int = WorkerThreadPool.add_group_task(simulate, EXPECTED.size())
	WorkerThreadPool.wait_for_group_task_completion(group)
	for i: int in EXPECTED.size():
		var steps: Array = results[i]
		var name_in_log: String = "%s / %s" % [HEROES[i / 3], MODES[i % 3]]
		for step: int in steps.size():
			var at: Vector4 = steps[step]
			var label: String = "%s / %s" % [name_in_log, " + ".join(PATH[step])]
			gut.p("%s: chegou e venceu %.0f%%, %.1f turnos, -%.0f%%, nível %.1f" % [label, at.x, at.y, at.z, at.w])
			if step < steps.size() - 1:
				assert_gt(at.x, 95.0, label)
				if MODES[i % 3] == &"aventura":
					assert_lte(at.z, ELITE_LOSS if step == steps.size() - 2 else COMMON_LOSS, label)
		assert_almost_eq((steps[-1] as Vector4).x, EXPECTED[i], TOLERANCE, name_in_log)
		assert_between((steps[-1] as Vector4).w, 8.5, 9.0, "nível no chefe: " + name_in_log)


# Fim da região 1: nível 6, descansado, com a habilidade da rota, a fusão e três poções.
func _arrival(hero: HeroData) -> ProgressSnapshot:
	var start := ProgressSnapshot.new()
	start.level = ARRIVAL_LEVEL
	start.life = 999.0
	start.magic = 999.0
	start.coins = 60
	start.items = {&"pocao": 3}
	start.skills = [hero.battle.later_skills[0].id]
	for fusion: FusionData in hero.battle.fusions:
		start.skills.append(fusion.result.id)
	return start
