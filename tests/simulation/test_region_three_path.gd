extends GutTest
## O caminho da região 3 nos três modos, com cada herói chegando como sai da região 2.
## Na rota da encruzilhada ele aprende a terceira lição, e o acampamento vem logo depois.
## A tabela do chefe está em docs/DIFICULDADE.md.

const COMMON_LOSS: float = 25.0
const ELITE_LOSS: float = 35.0
const TOLERANCE: float = 7.0
const BLOW_LIMIT: float = 0.6
const FIGHTS: int = 400
const ARRIVAL_LEVEL: int = 10
const HEROES: Array[StringName] = [&"dodo", &"binga", &"daniel", &"gustavo", &"serginho", &"rael", &"mauricio", &"anderson", &"pedro"]
const MODES: Array[StringName] = [&"historia", &"aventura", &"isekai_raiz"]
const PATH: Array[Array] = [
	["minhoca_de_graxa"],
	["besouro_de_betume", "minhoca_de_graxa"],
	["diabrete_da_brasa", "minhoca_de_graxa"],
	[],
	["boi_de_carga", "diabrete_da_brasa"],
	["escaravelho_blindado"],
	["verme_da_refinaria"],
]
## A luta vazia do caminho é a da rota de cada um.
const ROUTE_STEP: int = 3
const VALVES: Array = ["besouro_de_betume", "besouro_de_betume"]
const WELL: Array = ["diabrete_da_brasa", "diabrete_da_brasa"]
const STORM: Array = ["boi_de_carga", "minhoca_de_graxa"]
const ROUTES: Dictionary[StringName, Array] = {
	&"dodo": VALVES, &"anderson": VALVES, &"pedro": VALVES,
	&"binga": WELL, &"gustavo": WELL, &"rael": WELL,
	&"daniel": STORM, &"serginho": STORM, &"mauricio": STORM,
}
## O que ele leva ao chegar, sempre com a segunda fusão.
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
## O que ele leva depois da rota. A lição entra no lugar da habilidade que menos ajuda contra o Verme.
const ROUTE_BUILDS: Dictionary[StringName, Array] = {
	&"dodo": [&"reprovado", &"livro_aberto", &"prova_surpresa", &"conselho_de_classe"],
	&"binga": [&"jato", &"tanque_cheio", &"reabastecer", &"ducha_gratis"],
	&"daniel": [&"invocar", &"respira_fundo", &"duo", &"carry"],
	&"gustavo": [&"pega_emprestado", &"fiado", &"calote_geral", &"nome_limpo"],
	&"serginho": [&"reposicao", &"pega_no_fundo", &"vencido", &"leve_3_pague_2"],
	&"rael": [&"serra_quente", &"puxar_a_corda", &"corte_final", &"sofrencia"],
	&"mauricio": [&"arremesso_de_processo", &"agravante", &"habeas_corpus", &"pena_maxima"],
	&"anderson": [&"formula_vermelha", &"trocar_cartucho", &"modo_rascunho", &"frente_e_verso"],
	&"pedro": [&"embaralhar", &"carta_na_manga", &"carga_maxima", &"baralho_viciado"],
}
## Vitória contra o Verme. Uma linha por herói, na ordem de HEROES.
const EXPECTED: Array[float] = [
	98.0, 67.0, 25.0,
	98.0, 63.0, 39.0,
	100.0, 67.0, 41.0,
	95.0, 64.0, 44.0,
	99.0, 80.0, 62.0,
	100.0, 71.0, 45.0,
	99.0, 68.0, 39.0,
	98.0, 59.0, 33.0,
	99.0, 70.0, 51.0,
]


func test_path_and_boss_match_the_document() -> void:
	var simulator := BattleSimulator.new()
	simulator.uses_tree = true
	var paths: Array[Array] = []
	var builds: Array[Array] = []
	for id: StringName in HEROES:
		paths.append(_path_of(id))
		var build: Array[StringName] = []
		build.assign(ROUTE_BUILDS[id])
		builds.append(build)
	var heroes: Array[HeroData] = []
	var starts: Array[ProgressSnapshot] = []
	var modes: Array[ModeData] = []
	for id: StringName in HEROES:
		heroes.append(load("res://data/heroes/%s.tres" % id) as HeroData)
		starts.append(_arrival(heroes[-1], id))
	for id: StringName in MODES:
		modes.append(load("res://data/modes/%s.tres" % id) as ModeData)
	var results: Array[Array] = []
	results.resize(EXPECTED.size())
	var simulate: Callable = func(i: int) -> void:
		results[i] = simulator.run_path(
			heroes[i / 3], modes[i % 3], paths[i / 3], FIGHTS, 60 + i, starts[i / 3],
			[heroes[i / 3].battle.later_skills[2]] as Array[SkillData], ROUTE_STEP, builds[i / 3]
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
		assert_between((steps[-1] as Vector4).w, 12.5, 13.0, "nível no chefe: " + name_in_log)


func _path_of(id: StringName) -> Array[Array]:
	var path: Array[Array] = []
	for ids: Array in PATH:
		var foes: Array = ids if not ids.is_empty() else ROUTES[id]
		path.append(foes.map(func(foe: String) -> EnemyData: return load("res://data/enemies/%s.tres" % foe)))
	return path


# Fim da região 2: nível 10, descansado, com as duas lições, as duas fusões e três poções.
func _arrival(hero: HeroData, id: StringName) -> ProgressSnapshot:
	var start := ProgressSnapshot.new()
	start.level = ARRIVAL_LEVEL
	start.life = 999.0
	start.magic = 999.0
	start.coins = 90
	start.items = {&"pocao": 3}
	for skill: SkillData in hero.battle.later_skills.slice(0, 2):
		start.skills.append(skill.id)
	for fusion: FusionData in hero.battle.fusions:
		start.skills.append(fusion.result.id)
	start.equipped.assign(BUILDS[id])
	return start


## Regra de justiça do documento: nem a emboscada saindo do fogo tira mais de 60% da vida em Aventura.
func test_no_boss_blow_takes_more_than_the_limit() -> void:
	var config: CombatConfig = load("res://data/combat_config.tres")
	var boss: EnemyData = load("res://data/enemies/verme_da_refinaria.tres")
	for id: StringName in HEROES:
		var hero: HeroData = load("res://data/heroes/%s.tres" % id)
		var progress := HeroProgress.new(hero.battle, load("res://data/campaign_config.tres"))
		var start := _arrival(hero, id)
		start.level = boss.level
		progress.restore(start)
		for phase: EnemyPhaseData in boss.phases:
			for move: EnemyMoveData in phase.moves:
				var blow: float = move.power * move.burning_multiplier * config.max_variation
				blow *= boss.attack / (boss.attack + progress.stats.defense)
				assert_lte(blow / progress.stats.life, BLOW_LIMIT, "%s / %s" % [id, move.display_name])
