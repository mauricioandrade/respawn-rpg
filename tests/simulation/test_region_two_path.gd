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
	[],
	["mumia_da_enfermaria", "repetente"],
	["carnical_da_cantina"],
	["diretora_espectral"],
]
## A luta vazia do caminho é a da rota de cada um, e nela ele aprende a segunda lição. Na fogueira seguinte, cria a segunda fusão.
const ROUTE_STEP: int = 3
const LIBRARY: Array = ["mumia_da_enfermaria", "inspetor_de_osso"]
const LABORATORY: Array = ["inspetor_de_osso", "inspetor_de_osso"]
const COURT: Array = ["repetente", "repetente", "repetente"]
const ROUTES: Dictionary[StringName, Array] = {
	&"dodo": LIBRARY, &"mauricio": LIBRARY, &"daniel": LIBRARY,
	&"binga": LABORATORY, &"anderson": LABORATORY, &"rael": LABORATORY,
	&"pedro": COURT, &"serginho": COURT, &"gustavo": COURT,
}
## O que ele leva depois da rota, sempre com a segunda fusão.
const BUILDS: Dictionary[StringName, Array] = {
	&"dodo": [&"reprovado", &"silencio_na_sala", &"prova_surpresa", &"conselho_de_classe"],
	&"binga": [&"jato", &"faisca", &"reabastecer", &"ducha_gratis"],
	&"daniel": [&"invocar", &"respira_fundo", &"suporte", &"carry"],
	&"gustavo": [&"pega_emprestado", &"agora_vai", &"calote_geral", &"nome_limpo"],
	&"serginho": [&"etiqueta", &"pega_no_fundo", &"vencido", &"leve_3_pague_2"],
	&"rael": [&"corte_serrado", &"puxar_a_corda", &"corte_final", &"sofrencia"],
	&"mauricio": [&"arremesso_de_processo", &"agravante", &"prisao_preventiva", &"pena_maxima"],
	&"anderson": [&"formula_vermelha", &"trocar_cartucho", &"tinta_preta", &"frente_e_verso"],
	&"pedro": [&"embaralhar", &"carta_na_manga", &"chuva_de_cartas", &"baralho_viciado"],
}
## Vitória contra a Diretora. Uma linha por herói, na ordem de HEROES.
const EXPECTED: Array[float] = [
	100.0, 75.0, 25.0,
	100.0, 75.0, 38.0,
	100.0, 63.0, 24.0,
	97.0, 62.0, 50.0,
	100.0, 65.0, 22.0,
	100.0, 62.0, 41.0,
	100.0, 78.0, 50.0,
	99.0, 67.0, 15.0,
	100.0, 73.0, 43.0,
]


func test_path_and_boss_match_the_document() -> void:
	var simulator := BattleSimulator.new()
	simulator.uses_tree = true
	var heroes: Array[HeroData] = []
	var modes: Array[ModeData] = []
	var starts: Array[ProgressSnapshot] = []
	var paths: Array[Array] = []
	var builds: Array[Array] = []
	for id: StringName in HEROES:
		var path: Array[Array] = []
		for ids: Array in PATH:
			var foes: Array = ids if not ids.is_empty() else ROUTES[id]
			path.append(foes.map(func(foe: String) -> EnemyData: return load("res://data/enemies/%s.tres" % foe)))
		paths.append(path)
		var build: Array[StringName] = []
		build.assign(BUILDS[id])
		builds.append(build)
		heroes.append(load("res://data/heroes/%s.tres" % id) as HeroData)
		starts.append(_arrival(heroes[-1]))
	for id: StringName in MODES:
		modes.append(load("res://data/modes/%s.tres" % id) as ModeData)
	var results: Array[Array] = []
	results.resize(EXPECTED.size())
	var simulate: Callable = func(i: int) -> void:
		var hero: HeroData = heroes[i / 3]
		results[i] = simulator.run_path(
			hero, modes[i % 3], paths[i / 3], FIGHTS, 40 + i, starts[i / 3],
			[hero.battle.later_skills[1], hero.battle.fusions[1].result] as Array[SkillData], ROUTE_STEP, builds[i / 3]
		)
	var group: int = WorkerThreadPool.add_group_task(simulate, EXPECTED.size())
	WorkerThreadPool.wait_for_group_task_completion(group)
	for i: int in EXPECTED.size():
		var steps: Array = results[i]
		var name_in_log: String = "%s / %s" % [HEROES[i / 3], MODES[i % 3]]
		for step: int in steps.size():
			var at: Vector4 = steps[step]
			var label: String = "%s / %s" % [name_in_log, " + ".join(PATH[step]) if step != ROUTE_STEP else "rota"]
			gut.p("%s: chegou e venceu %.0f%%, %.1f turnos, -%.0f%%, nível %.1f" % [label, at.x, at.y, at.z, at.w])
			if step < steps.size() - 1:
				assert_gt(at.x, 95.0, label)
				if MODES[i % 3] == &"aventura":
					assert_lte(at.z, ELITE_LOSS if step in [ROUTE_STEP, steps.size() - 2] else COMMON_LOSS, label)
		assert_almost_eq((steps[-1] as Vector4).x, EXPECTED[i], TOLERANCE, name_in_log)
		assert_between((steps[-1] as Vector4).w, 8.5, 9.0, "nível no chefe: " + name_in_log)


func test_skipping_the_route_still_reaches_the_boss_at_level_nine() -> void:
	var config: CampaignConfig = load("res://data/campaign_config.tres")
	var hero: HeroData = load("res://data/heroes/dodo.tres")
	var progress := HeroProgress.new(hero.battle, config)
	progress.restore(_arrival(hero))
	for ids: Array in PATH.slice(0, -1):
		if ids.is_empty():
			continue
		var enemies: Array[EnemyData] = []
		for id: String in ids:
			enemies.append(load("res://data/enemies/%s.tres" % id))
		progress.win(Battle.new(
			progress.stats, progress.items, enemies, load("res://data/modes/aventura.tres"),
			load("res://data/combat_config.tres"), RandomNumberGenerator.new()
		))
	assert_eq(progress.level, 9)


# Fim da região 1: nível 6, descansado, com a habilidade da rota, a fusão e três poções.
func _arrival(hero: HeroData) -> ProgressSnapshot:
	var start := ProgressSnapshot.new()
	start.level = ARRIVAL_LEVEL
	start.life = 999.0
	start.magic = 999.0
	start.coins = 60
	start.items = {&"pocao": 3}
	start.skills = [hero.battle.later_skills[0].id]
	start.skills.append(hero.battle.fusions[0].result.id)
	return start
