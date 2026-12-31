extends GutTest
## Quanto cada ramo completo ajuda contra o Rei Demônio, no nível 20 e com a própria lembrança.
## A vida do Rei já conta com ela: com a árvore, cada herói volta à porcentagem de antes de ela existir.
## As metas estão em docs/ARVORE.md.

const FIGHTS: int = 600
const LEVEL: int = 20
const BRANCHES: int = 3
## Vitórias de cada um antes da árvore, com o Rei antigo. A média dos três ramos fica perto disto.
## O Rael tinha 90. A meta dele baixou de propósito, porque a build mais forte passava da de todos.
const BEFORE: Dictionary[StringName, float] = {
	&"binga": 65.0, &"dodo": 73.0, &"daniel": 61.0, &"gustavo": 52.0, &"serginho": 60.0,
	&"rael": 80.0, &"mauricio": 61.0, &"anderson": 51.0, &"pedro": 68.0,
}
const MOST_CHANGE: float = 5.0
## Distância entre os ramos do mesmo herói.
const MOST_SPREAD: float = 8.0
## Margem do sorteio.
const TOLERANCE: float = 5.0
## Perto de metade das lutas ganhas, a mesma diferença de força vira mais pontos.
const SPREAD_TOLERANCE: float = 7.0
## Cada ramo pede uma build. Vale a melhor destas, com e sem árvore: assim a conta é só da árvore.
const BUILDS: Dictionary[StringName, Array] = {
	&"binga": [
		[&"completa_ai", &"tanque_cheio", &"reabastecer", &"ducha_gratis"],
		[&"jato", &"faisca", &"reabastecer", &"barreira_de_calor"],
		[&"poca", &"faisca", &"reabastecer", &"ducha_gratis"],
		[&"completa_ai", &"faisca", &"reabastecer", &"ducha_gratis"],
		[&"bituca_acesa", &"tanque_cheio", &"reabastecer", &"ducha_gratis"],
		[&"jato", &"tanque_cheio", &"reabastecer", &"barreira_de_calor"],
	],
	&"dodo": [
		[&"reprovado", &"livro_aberto", &"prova_surpresa", &"professor_titular"],
		[&"reprovado", &"dever_de_casa", &"prova_surpresa", &"professor_titular"],
		[&"reprovado", &"livro_aberto", &"recreio", &"professor_titular"],
		[&"conselho_de_classe", &"livro_aberto", &"recreio", &"professor_titular"],
		[&"conselho_de_classe", &"dever_de_casa", &"prova_surpresa", &"professor_titular"],
		[&"reprovado", &"dever_de_casa", &"recreio", &"professor_titular"],
	],
	&"daniel": [
		[&"invocar", &"respira_fundo", &"conta_smurf", &"carry"],
		[&"invocar", &"respira_fundo", &"duo", &"carry"],
		[&"invocar", &"lag", &"suporte", &"carry"],
		[&"invocar", &"respira_fundo", &"suporte", &"carry"],
		[&"invocar", &"lag", &"respira_fundo", &"carry"],
		[&"espirito_bugado", &"respira_fundo", &"conta_smurf", &"carry"],
	],
	&"gustavo": [
		[&"pega_emprestado", &"flecha_perdida", &"fiador", &"nome_limpo"],
		[&"pega_emprestado", &"agora_vai", &"fiador", &"passa_o_pix"],
		[&"pega_emprestado", &"flecha_perdida", &"fiador", &"rolar_a_divida"],
		[&"agora_vai", &"flecha_perdida", &"fiador", &"fiado"],
		[&"pega_emprestado", &"flecha_perdida", &"o_fiador_fugiu", &"passa_o_pix"],
	],
	&"serginho": [
		[&"etiqueta", &"vencido", &"preco_congelado", &"fim_de_expediente"],
		[&"etiqueta", &"leve_3_pague_2", &"preco_congelado", &"fim_de_expediente"],
		[&"etiqueta", &"pilha_de_refri", &"reposicao", &"fim_de_expediente"],
		[&"etiqueta", &"pega_no_fundo", &"vencido", &"preco_congelado"],
		[&"pega_no_fundo", &"vencido", &"reposicao", &"fim_de_expediente"],
	],
	&"rael": [
		[&"serra_quente", &"ferida_aberta", &"deu_match", &"sofrencia"],
		[&"corte_serrado", &"puxar_a_corda", &"corte_final", &"sofrencia"],
		[&"corte_serrado", &"textao", &"deu_match", &"sofrencia"],
		[&"corte_final", &"ferida_aberta", &"deu_match", &"sofrencia"],
		[&"corte_serrado", &"cantada", &"deu_match", &"corte_final"],
	],
	&"mauricio": [
		[&"arremesso_de_processo", &"pena_perpetua", &"habeas_corpus", &"pena_maxima"],
		[&"arremesso_de_processo", &"pena_perpetua", &"habeas_corpus", &"sentenca"],
		[&"intimacao", &"juros_de_mora", &"agravante", &"sentenca"],
		[&"arremesso_de_processo", &"juros_de_mora", &"habeas_corpus", &"pena_maxima"],
		[&"arremesso_de_processo", &"pena_perpetua", &"liminar", &"pena_maxima"],
	],
	&"anderson": [
		[&"coquetel_cmyk", &"trocar_cartucho", &"modo_rascunho", &"frente_e_verso"],
		[&"formula_vermelha", &"trocar_cartucho", &"coquetel_cmyk", &"formula_verde"],
		[&"formula_vermelha", &"trocar_cartucho", &"formula_verde", &"recarga_pirata"],
		[&"formula_vermelha", &"trocar_cartucho", &"formula_azul", &"coquetel_cmyk"],
		[&"formula_vermelha", &"trocar_cartucho", &"coquetel_cmyk", &"frente_e_verso"],
	],
	&"pedro": [
		[&"superset", &"carta_na_manga", &"carga_maxima", &"ate_a_falha"],
		[&"chuva_de_cartas", &"carta_na_manga", &"carga_maxima", &"ate_a_falha"],
		[&"mais_uma_repeticao", &"carta_marcada", &"superset", &"ate_a_falha"],
		[&"embaralhar", &"carta_na_manga", &"superset", &"ate_a_falha"],
		[&"drop_set", &"carta_na_manga", &"superset", &"ate_a_falha"],
	],
}

var _config: CampaignConfig = load("res://data/campaign_config.tres")


func test_binga() -> void:
	_check(&"binga")


func test_dodo() -> void:
	_check(&"dodo")


func test_daniel() -> void:
	_check(&"daniel")


func test_gustavo() -> void:
	_check(&"gustavo")


func test_serginho() -> void:
	_check(&"serginho")


func test_rael() -> void:
	_check(&"rael")


func test_mauricio() -> void:
	_check(&"mauricio")


func test_anderson() -> void:
	_check(&"anderson")


func test_pedro() -> void:
	_check(&"pedro")


func _check(id: StringName) -> void:
	var simulator := BattleSimulator.new()
	var mode: ModeData = load("res://data/modes/aventura.tres")
	var king: Array[EnemyData] = [load("res://data/enemies/rei_%s.tres" % id)]
	var branches: Array[TreeBranchData] = (load("res://data/heroes/%s.tres" % id) as HeroData).battle.tree_branches
	var builds: Array = BUILDS[id]
	var trees: Array[TreeBranchData] = [null]
	trees.append_array(branches)
	var fighters: Array[HeroData] = []
	for tree: TreeBranchData in trees:
		for build: Array in builds:
			fighters.append(_hero(id, tree, build))
	var results: Array[float] = []
	results.resize(fighters.size())
	# A mesma seed para a mesma build: a diferença é só da árvore.
	var simulate: Callable = func(i: int) -> void:
		results[i] = simulator.run(fighters[i], mode, king, 3, FIGHTS, 700 + i % builds.size()).x
	WorkerThreadPool.wait_for_group_task_completion(WorkerThreadPool.add_group_task(simulate, results.size()))
	var best: Array[float] = []
	for t: int in trees.size():
		var wins: Array[float] = results.slice(t * builds.size(), (t + 1) * builds.size())
		best.append(wins.max())
		gut.p("%-7s %-11s melhor %3.0f   %s" % [
			id, trees[t].display_name if trees[t] != null else "sem árvore", best[t],
			" ".join(wins.map(func(win: float) -> String: return "%3.0f" % win))
		])
	for b: int in BRANCHES:
		assert_gt(best[b + 1], best[0] - SPREAD_TOLERANCE, "não atrapalha: %s" % branches[b].id)
	assert_lte(best.slice(1).max() - best.slice(1).min(), MOST_SPREAD + SPREAD_TOLERANCE, id)
	var mean: float = (best[1] + best[2] + best[3]) / BRANCHES
	assert_almost_eq(mean, BEFORE[id], MOST_CHANGE + TOLERANCE, id)


# Com um ramo inteiro, os 3 pontos que sobram vão para os dois primeiros nós do seguinte e um do outro.
func _hero(id: StringName, branch: TreeBranchData, build: Array) -> HeroData:
	var hero: HeroData = (load("res://data/heroes/%s.tres" % id) as HeroData).duplicate()
	var progress := HeroProgress.new(hero.battle, _config)
	progress.level = LEVEL
	for skill: SkillData in hero.battle.later_skills:
		progress.learn(skill)
	for fusion: FusionData in hero.battle.fusions:
		progress.learn(fusion.result)
	for keepsake: KeepsakeData in _config.keepsakes:
		if keepsake.owner == id:
			progress.carry(keepsake)
	if branch != null:
		var branches: Array[TreeBranchData] = hero.battle.tree_branches
		var place: int = branches.find(branch)
		for step: Array in [[0, 4], [1, 2], [2, 1]]:
			for i: int in step[1]:
				progress.tree.light(branches[(place + step[0]) % BRANCHES])
		assert(progress.tree.points() == 0)
	hero.battle = progress.stats.duplicate()
	var equipped: Array[SkillData] = []
	for skill: SkillData in progress.known_skills():
		if skill.id in build:
			equipped.append(progress.tree.improved(skill))
	hero.battle.skills = equipped
	return hero
