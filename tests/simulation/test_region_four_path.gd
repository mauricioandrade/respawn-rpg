extends GutTest
## O caminho da região 4 nos três modos, com cada herói chegando como sai da região 3.
## Na rota da encruzilhada ele aprende a quarta lição, e o acampamento vem logo depois.
## As três lutas da subida saem com uma fogueira só, antes da primeira.
## A tabela do chefe está em docs/DIFICULDADE.md.

const COMMON_LOSS: float = 25.0
const ELITE_LOSS: float = 35.0
const TOLERANCE: float = 7.0
const BLOW_LIMIT: float = 0.6
const FIGHTS: int = 400
const ARRIVAL_LEVEL: int = 14
const HEROES: Array[StringName] = [&"dodo", &"binga", &"daniel", &"gustavo", &"serginho", &"rael", &"mauricio", &"anderson", &"pedro"]
const MODES: Array[StringName] = [&"historia", &"aventura", &"isekai_raiz"]
const PATH: Array[Array] = [
	["vela_penada"],
	["guarda_da_cripta", "alma_na_fila"],
	["escrivao_de_chifre", "vela_penada"],
	[],
	["alma_na_fila", "vela_penada"],
	["guarda_da_cripta", "escrivao_de_chifre"],
	["carcereiro_das_almas"],
	[],
]
## A primeira luta vazia é a da rota de cada um, e a última, a do Rival.
const ROUTE_STEP: int = 3
const ARCHIVE: Array = ["escrivao_de_chifre", "alma_na_fila"]
const LIFT: Array = ["guarda_da_cripta", "guarda_da_cripta"]
const LODGE: Array = ["vela_penada", "vela_penada", "alma_na_fila"]
const ROUTES: Dictionary[StringName, Array] = {
	&"binga": ARCHIVE, &"gustavo": ARCHIVE, &"anderson": ARCHIVE,
	&"dodo": LIFT, &"serginho": LIFT, &"rael": LIFT,
	&"daniel": LODGE, &"mauricio": LODGE, &"pedro": LODGE,
}
## Antes da subida e no topo.
const CAMPS: Array[int] = [4, 7]
## O que ele leva ao chegar, com as três lições e as duas fusões aprendidas.
const BUILDS: Dictionary[StringName, Array] = {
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
## O que ele leva depois da rota. A lição entra no lugar da habilidade que menos ajuda contra o Rival.
const ROUTE_BUILDS: Dictionary[StringName, Array] = {
	&"dodo": [&"reprovado", &"livro_aberto", &"prova_surpresa", &"recreio"],
	&"binga": [&"bituca_acesa", &"tanque_cheio", &"reabastecer", &"ducha_gratis"],
	&"daniel": [&"invocar", &"respira_fundo", &"incorporar", &"carry"],
	&"gustavo": [&"pega_emprestado", &"fiado", &"fiador", &"nome_limpo"],
	&"serginho": [&"etiqueta", &"pega_no_fundo", &"vencido", &"preco_congelado"],
	&"rael": [&"serra_quente", &"ferida_aberta", &"corte_final", &"sofrencia"],
	&"mauricio": [&"arremesso_de_processo", &"juros_de_mora", &"habeas_corpus", &"pena_maxima"],
	&"anderson": [&"limpar_cabecote", &"trocar_cartucho", &"modo_rascunho", &"frente_e_verso"],
	&"pedro": [&"superset", &"carta_na_manga", &"carga_maxima", &"baralho_viciado"],
}
## Vitória contra o Rival. Uma linha por herói, na ordem de HEROES.
const EXPECTED: Array[float] = [
	98.0, 55.0, 24.0,
	100.0, 62.0, 31.0,
	99.0, 59.0, 24.0,
	97.0, 60.0, 26.0,
	97.0, 61.0, 40.0,
	100.0, 61.0, 14.0,
	100.0, 56.0, 18.0,
	99.0, 64.0, 22.0,
	100.0, 60.0, 18.0,
]


func test_path_and_boss_match_the_document() -> void:
	var simulator := BattleSimulator.new()
	simulator.uses_tree = true
	var heroes: Array[HeroData] = []
	var starts: Array[ProgressSnapshot] = []
	var paths: Array[Array] = []
	var modes: Array[ModeData] = []
	var builds: Array[Array] = []
	for id: StringName in HEROES:
		heroes.append(load("res://data/heroes/%s.tres" % id) as HeroData)
		starts.append(_arrival(heroes[-1], id))
		paths.append(_path_of(id))
		var build: Array[StringName] = []
		build.assign(ROUTE_BUILDS[id])
		builds.append(build)
	for id: StringName in MODES:
		modes.append(load("res://data/modes/%s.tres" % id) as ModeData)
	var results: Array[Array] = []
	results.resize(EXPECTED.size())
	var simulate: Callable = func(i: int) -> void:
		results[i] = simulator.run_path(
			heroes[i / 3], modes[i % 3], paths[i / 3], FIGHTS, 90 + i, starts[i / 3],
			[heroes[i / 3].battle.later_skills[3]] as Array[SkillData], ROUTE_STEP, builds[i / 3], CAMPS
		)
	var group: int = WorkerThreadPool.add_group_task(simulate, EXPECTED.size())
	WorkerThreadPool.wait_for_group_task_completion(group)
	for i: int in EXPECTED.size():
		var steps: Array = results[i]
		var name_in_log: String = "%s / %s" % [HEROES[i / 3], MODES[i % 3]]
		for step: int in steps.size():
			var at: Vector4 = steps[step]
			var label: String = "%s / luta %d" % [name_in_log, step + 1]
			gut.p("%s: chegou e venceu %.0f%%, %.1f turnos, -%.0f%%, nível %.1f" % [label, at.x, at.y, at.z, at.w])
			if step < steps.size() - 1:
				assert_gt(at.x, 95.0, label)
				if MODES[i % 3] == &"aventura":
					assert_lte(at.z, ELITE_LOSS if step in [ROUTE_STEP, steps.size() - 2] else COMMON_LOSS, label)
		assert_almost_eq((steps[-1] as Vector4).x, EXPECTED[i], TOLERANCE, name_in_log)
		# Subir de nível cura tudo: no meio da subida, isso estragaria a sequência.
		assert_eq((steps[4] as Vector4).w, (steps[6] as Vector4).w, "mesmo nível na subida: " + name_in_log)


func _path_of(id: StringName) -> Array[Array]:
	var path: Array[Array] = []
	for ids: Array in PATH:
		path.append(ids.map(func(foe: String) -> EnemyData: return load("res://data/enemies/%s.tres" % foe)))
	path[ROUTE_STEP] = ROUTES[id].map(func(foe: String) -> EnemyData: return load("res://data/enemies/%s.tres" % foe))
	path[-1] = [_rival(id)]
	return path


func _rival(id: StringName) -> EnemyData:
	return load("res://data/enemies/rival_%s.tres" % id)


# Fim da região 3: descansado, com as três lições, as duas fusões e três poções.
func _arrival(hero: HeroData, id: StringName) -> ProgressSnapshot:
	var start := ProgressSnapshot.new()
	start.level = ARRIVAL_LEVEL
	start.life = 999.0
	start.magic = 999.0
	start.coins = 90
	start.items = {&"pocao": 3}
	for skill: SkillData in hero.battle.later_skills.slice(0, 3):
		start.skills.append(skill.id)
	for fusion: FusionData in hero.battle.fusions:
		start.skills.append(fusion.result.id)
	start.equipped.assign(BUILDS[id])
	return start


## Regra de justiça do documento: nem o Espelho cheio nem o golpe reforçado tiram mais de 60% da vida em Aventura.
func test_no_boss_blow_takes_more_than_the_limit() -> void:
	var config: CombatConfig = load("res://data/combat_config.tres")
	for id: StringName in HEROES:
		var hero: HeroData = load("res://data/heroes/%s.tres" % id)
		var boss: EnemyData = _rival(id)
		var progress := HeroProgress.new(hero.battle, load("res://data/campaign_config.tres"))
		var start := _arrival(hero, id)
		start.level = boss.level
		progress.restore(start)
		for phase: EnemyPhaseData in boss.phases:
			var rally: float = phase.moves.map(func(move: EnemyMoveData) -> float: return move.rally_multiplier).max()
			for move: EnemyMoveData in phase.moves:
				var blow: float = maxf(move.power, move.mirror_limit) * move.dry_multiplier * rally * config.max_variation
				blow *= boss.attack / (boss.attack + progress.stats.defense)
				assert_lte(blow / progress.stats.life, BLOW_LIMIT, "%s / %s" % [id, move.display_name])
