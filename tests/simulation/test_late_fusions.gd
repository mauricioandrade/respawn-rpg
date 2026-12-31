extends GutTest
## As 18 fusões das regiões 3 e 4 numa boa combinação de cada herói, contra o próprio general:
## nenhuma inútil e nenhuma que ganhe sempre. As duas do Binga são medidas no Despachante do Além,
## porque o general dele tira proveito justamente de água e óleo.

## Por ramo da árvore: a conta é a média dos três.
const FIGHTS: int = 140
const BRANCHES: int = 3
const LEVEL: int = 18
const POTIONS: int = 3
const FIGHT_PLAN: Dictionary[StringName, Array] = {
	&"vazamento": [&"binga", &"despachante_do_alem", 14, [&"reabastecer", &"tanque_cheio", &"completa_ai"]],
	&"maco_inteiro": [&"binga", &"despachante_do_alem", 14, [&"reabastecer", &"tanque_cheio", &"ducha_gratis"]],
	&"dever_de_casa": [&"dodo", &"", LEVEL, [&"reprovado", &"prova_surpresa", &"professor_titular"]],
	&"recuperacao": [&"dodo", &"", LEVEL, [&"prova_surpresa", &"professor_titular", &"dever_de_casa"]],
	&"raid": [&"daniel", &"", LEVEL, [&"respira_fundo", &"conta_smurf", &"carry"]],
	&"speedrun": [&"daniel", &"", LEVEL, [&"respira_fundo", &"incorporar", &"raid"]],
	&"rolar_a_divida": [&"gustavo", &"", LEVEL, [&"pega_emprestado", &"fiador", &"flecha_perdida"]],
	&"o_fiador_fugiu": [&"gustavo", &"", LEVEL, [&"passa_o_pix", &"fiado", &"flecha_perdida"]],
	&"lote_vencido": [&"serginho", &"", LEVEL, [&"pega_no_fundo", &"vencido", &"fim_de_expediente"]],
	&"black_friday": [&"serginho", &"despachante_do_alem", 14, [&"vencido", &"reposicao", &"fim_de_expediente"]],
	&"churrasco_de_domingo": [&"rael", &"", LEVEL, [&"corte_serrado", &"deu_match", &"textao"]],
	&"textao": [&"rael", &"", LEVEL, [&"corte_serrado", &"cantada", &"deu_match"]],
	&"liminar": [&"mauricio", &"", LEVEL, [&"habeas_corpus", &"pena_perpetua", &"pena_maxima"]],
	&"divida_ativa": [&"mauricio", &"", LEVEL, [&"habeas_corpus", &"pena_perpetua", &"pena_maxima"]],
	&"impressao_em_lote": [&"anderson", &"", LEVEL, [&"trocar_cartucho", &"formula_verde", &"coquetel_cmyk"]],
	&"recarga_pirata": [&"anderson", &"", LEVEL, [&"trocar_cartucho", &"formula_verde", &"coquetel_cmyk"]],
	&"drop_set": [&"pedro", &"", LEVEL, [&"carta_na_manga", &"ate_a_falha", &"treino_completo"]],
	&"treino_completo": [&"pedro", &"", LEVEL, [&"carta_na_manga", &"superset", &"ate_a_falha"]],
}
const GENERALS: Dictionary[StringName, StringName] = {
	&"dodo": &"tarkrysio",
	&"binga": &"seu_completa",
	&"daniel": &"rito_jogos",
	&"gustavo": &"tonho_strala",
	&"serginho": &"vraunelas",
	&"rael": &"tokinho",
	&"mauricio": &"bolsolauro",
	&"anderson": &"hepson",
	&"pedro": &"cariri",
}


func test_no_late_fusion_is_useless_or_dominant() -> void:
	var simulator := BattleSimulator.new()
	var mode: ModeData = load("res://data/modes/aventura.tres")
	var ids: Array[StringName] = FIGHT_PLAN.keys()
	var heroes: Array[HeroData] = []
	var foes: Array = []
	for id: StringName in ids:
		var plan: Array = FIGHT_PLAN[id]
		for branch: int in BRANCHES:
			heroes.append(_hero(plan[0], plan[2], plan[3] + [id], branch))
		var foe: StringName = plan[1] if plan[1] != &"" else GENERALS[plan[0]]
		foes.append([load("res://data/enemies/%s.tres" % foe)] as Array[EnemyData])
	var results: Array[Vector3] = []
	results.resize(heroes.size())
	var simulate: Callable = func(i: int) -> void:
		results[i] = simulator.run(heroes[i], mode, foes[i / BRANCHES], POTIONS, FIGHTS, 700 + i)
	var group: int = WorkerThreadPool.add_group_task(simulate, heroes.size())
	WorkerThreadPool.wait_for_group_task_completion(group)
	for i: int in ids.size():
		var mean: Vector3 = (results[i * BRANCHES] + results[i * BRANCHES + 1] + results[i * BRANCHES + 2]) / BRANCHES
		gut.p("%s: %.0f%% em %.0f turnos" % [ids[i], mean.x, mean.y])
		assert_between(mean.x, 45.0, 97.0, ids[i])


func _hero(id: StringName, level: int, skills: Array, branch: int) -> HeroData:
	var hero: HeroData = (load("res://data/heroes/%s.tres" % id) as HeroData).duplicate()
	var progress := HeroProgress.new(hero.battle, load("res://data/campaign_config.tres"))
	progress.level = level
	var equipped: Array[SkillData] = BattleSimulator.equip_with_tree(progress, hero, skills, branch)
	hero.battle = progress.stats.duplicate()
	hero.battle.skills = equipped
	return hero
