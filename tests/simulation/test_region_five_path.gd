extends GutTest
## O caminho comum do castelo nos três modos, com cada herói chegando como sai da torre.
## A entrada de cada um, onde ele aprende a última habilidade, as duas lutas da Ala do Óleo, a fogueira, as três da Ala da Guarda sem descanso no meio,
## outra fogueira e o general de cada um.
## A tabela está em docs/DIFICULDADE.md.

const COMMON_LOSS: float = 25.0
const ELITE_LOSS: float = 35.0
const BLOW_LIMIT: float = 0.6
const FIGHTS: int = 400
const ARRIVAL_LEVEL: int = 17
const HEROES: Array[StringName] = [&"dodo", &"binga", &"daniel", &"gustavo", &"serginho", &"rael", &"mauricio", &"anderson", &"pedro"]
const MODES: Array[StringName] = [&"historia", &"aventura", &"isekai_raiz"]
## A luta da entrada: Portão, Fornalhas e Cripta.
const GATE: Array[String] = ["minotauro_da_seguranca", "estagiario_do_inferno"]
const FURNACE: Array[String] = ["cobrador_de_metas", "estagiario_do_inferno"]
const CRYPT: Array[String] = ["caveira_de_plantao", "caveira_de_plantao"]
const ENTRIES: Dictionary[StringName, Array] = {
	&"dodo": GATE, &"serginho": GATE, &"pedro": GATE,
	&"binga": FURNACE, &"rael": FURNACE, &"anderson": FURNACE,
	&"daniel": CRYPT, &"gustavo": CRYPT, &"mauricio": CRYPT,
}
const LESSON_STEP: int = 0
const PATH: Array[Array] = [
	["estagiario_do_inferno", "caveira_de_plantao"],
	["cobrador_de_metas", "estagiario_do_inferno"],
	["minotauro_da_seguranca", "caveira_de_plantao"],
	["minotauro_da_seguranca", "cobrador_de_metas"],
	["gerente_de_garras"],
]
## Entre as duas alas e na porta do general.
const CAMPS: Array[int] = [3, 6]
const GENERALS: Dictionary[StringName, String] = {
	&"dodo": "tarkrysio",
	&"binga": "seu_completa",
	&"daniel": "rito_jogos",
	&"gustavo": "tonho_strala",
	&"serginho": "vraunelas",
	&"rael": "tokinho",
	&"mauricio": "bolsolauro",
	&"anderson": "hepson",
	&"pedro": "cariri",
}
## Lutas opcionais, fora do caminho.
const GIANTS: Array[String] = ["fornalheiro", "devorador_de_curriculos", "superintendente_do_abismo"]
const TOLERANCE: float = 7.0
## Vitória contra o general. Uma linha por herói, na ordem de HEROES.
const EXPECTED: Array[float] = [
	99.0, 61.0, 22.0,
	100.0, 61.0, 32.0,
	100.0, 62.0, 28.0,
	98.0, 54.0, 30.0,
	98.0, 62.0, 39.0,
	100.0, 56.0, 25.0,
	99.0, 58.0, 18.0,
	99.0, 54.0, 12.0,
	100.0, 59.0, 22.0,
]
## Quem vence as cinco lutas comuns, por modo. Na Provação a Ala da Guarda já cobra caro.
const LEAST_WINS: Dictionary[StringName, float] = {&"historia": 97.0, &"aventura": 93.0, &"isekai_raiz": 45.0}
## O que ele leva ao chegar, com as quatro lições e as duas fusões aprendidas.
const BUILDS: Dictionary[StringName, Array] = {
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

## E depois da entrada, com a última habilidade.
const LAST_BUILDS: Dictionary[StringName, Array] = {
	&"dodo": [&"reprovado", &"livro_aberto", &"prova_surpresa", &"professor_titular"],
	&"binga": [&"completa_ai", &"tanque_cheio", &"reabastecer", &"ducha_gratis"],
	&"daniel": [&"invocar", &"respira_fundo", &"conta_smurf", &"carry"],
	&"gustavo": [&"pega_emprestado", &"flecha_perdida", &"fiador", &"nome_limpo"],
	&"serginho": [&"etiqueta", &"vencido", &"preco_congelado", &"fim_de_expediente"],
	&"rael": [&"serra_quente", &"ferida_aberta", &"deu_match", &"sofrencia"],
	&"mauricio": [&"arremesso_de_processo", &"pena_perpetua", &"habeas_corpus", &"pena_maxima"],
	&"anderson": [&"coquetel_cmyk", &"trocar_cartucho", &"modo_rascunho", &"frente_e_verso"],
	&"pedro": [&"superset", &"carta_na_manga", &"carga_maxima", &"ate_a_falha"],
}


func test_path_matches_the_document() -> void:
	var simulator := BattleSimulator.new()
	simulator.uses_tree = true
	var heroes: Array[HeroData] = []
	var starts: Array[ProgressSnapshot] = []
	var modes: Array[ModeData] = []
	var path: Array[Array] = []
	for id: StringName in HEROES:
		heroes.append(load("res://data/heroes/%s.tres" % id) as HeroData)
		starts.append(_arrival(heroes[-1], id))
	for id: StringName in MODES:
		modes.append(load("res://data/modes/%s.tres" % id) as ModeData)
	for ids: Array in PATH:
		path.append(ids.map(func(foe: String) -> EnemyData: return load("res://data/enemies/%s.tres" % foe)))
	var paths: Array[Array] = []
	for id: StringName in HEROES:
		var whole: Array[Array] = [ENTRIES[id].map(func(foe: String) -> EnemyData: return load("res://data/enemies/%s.tres" % foe))]
		whole.append_array(path)
		whole.append([_general(id)])
		paths.append(whole)
	var builds: Array[Array] = []
	for id: StringName in HEROES:
		var build: Array[StringName] = []
		build.assign(LAST_BUILDS[id])
		builds.append(build)
	var results: Array[Array] = []
	results.resize(HEROES.size() * MODES.size())
	var simulate: Callable = func(i: int) -> void:
		results[i] = simulator.run_path(
			heroes[i / 3], modes[i % 3], paths[i / 3], FIGHTS, 150 + i, starts[i / 3],
			[heroes[i / 3].battle.later_skills[4]] as Array[SkillData], LESSON_STEP, builds[i / 3], CAMPS
		)
	var group: int = WorkerThreadPool.add_group_task(simulate, results.size())
	WorkerThreadPool.wait_for_group_task_completion(group)
	for i: int in results.size():
		var steps: Array = results[i]
		var name_in_log: String = "%s / %s" % [HEROES[i / 3], MODES[i % 3]]
		for step: int in steps.size():
			var at: Vector4 = steps[step]
			var label: String = "%s / luta %d" % [name_in_log, step + 1]
			gut.p("%s: chegou e venceu %.0f%%, %.1f turnos, -%.0f%%, nível %.1f" % [label, at.x, at.y, at.z, at.w])
			if MODES[i % 3] == &"aventura" and step <= PATH.size():
				assert_lte(at.z, ELITE_LOSS if step == PATH.size() else COMMON_LOSS, label)
		assert_gt((steps[-2] as Vector4).x, LEAST_WINS[MODES[i % 3]], name_in_log)
		assert_almost_eq((steps[-1] as Vector4).x, EXPECTED[i], TOLERANCE, name_in_log)
		# Subir de nível cura tudo: no meio da Ala da Guarda, isso estragaria a sequência.
		assert_eq((steps[3] as Vector4).w, (steps[-2] as Vector4).w, "mesmo nível na Ala da Guarda: " + name_in_log)


func _general(id: StringName) -> EnemyData:
	return load("res://data/enemies/%s.tres" % GENERALS[id])


# Fim da região 4: descansado, com as quatro lições, as duas fusões e três poções.
func _arrival(hero: HeroData, id: StringName) -> ProgressSnapshot:
	var start := ProgressSnapshot.new()
	start.level = ARRIVAL_LEVEL
	start.life = 999.0
	start.magic = 999.0
	start.coins = 120
	start.items = {&"pocao": 3}
	for skill: SkillData in hero.battle.later_skills.slice(0, 4):
		start.skills.append(skill.id)
	for fusion: FusionData in hero.battle.fusions:
		start.skills.append(fusion.result.id)
	start.equipped.assign(BUILDS[id])
	return start


## Regra de justiça do documento: nenhum golpe tira mais de 60% da vida em Aventura, nem reforçado.
func test_no_blow_takes_more_than_the_limit() -> void:
	var config: CombatConfig = load("res://data/combat_config.tres")
	for id: StringName in HEROES:
		var hero: HeroData = load("res://data/heroes/%s.tres" % id)
		var progress := HeroProgress.new(hero.battle, load("res://data/campaign_config.tres"))
		progress.restore(_arrival(hero, id))
		for foes: Array in PATH + ENTRIES.values():
			var enemies: Array = foes.map(func(foe: String) -> EnemyData: return load("res://data/enemies/%s.tres" % foe))
			var rally: float = 1.0
			for enemy: EnemyData in enemies:
				for move: EnemyMoveData in enemy.moves:
					rally = maxf(rally, move.rally_multiplier)
			for enemy: EnemyData in enemies:
				for move: EnemyMoveData in enemy.moves:
					# Três usos do mesmo golpe já é luta mais longa que a meta.
					var blow: float = (move.power + 2.0 * move.power_per_use) * move.dry_multiplier * rally * config.max_variation
					blow *= enemy.attack / (enemy.attack + progress.stats.defense)
					assert_lte(blow / progress.stats.life, BLOW_LIMIT, "%s / %s" % [id, move.display_name])


## O mesmo para os três gigantes opcionais. Eles não sobem a força, mas têm golpe que cresce.
func test_no_giant_blow_takes_more_than_the_limit() -> void:
	var config: CombatConfig = load("res://data/combat_config.tres")
	for id: StringName in HEROES:
		var hero: HeroData = load("res://data/heroes/%s.tres" % id)
		var progress := HeroProgress.new(hero.battle, load("res://data/campaign_config.tres"))
		progress.restore(_arrival(hero, id))
		for foe: String in GIANTS:
			var enemy: EnemyData = load("res://data/enemies/%s.tres" % foe)
			for phase: EnemyPhaseData in enemy.phases:
				for move: EnemyMoveData in phase.moves:
					var blow: float = (move.power + 2.0 * move.power_per_use) * move.dry_multiplier * config.max_variation
					blow *= enemy.attack / (enemy.attack + progress.stats.defense)
					assert_lte(blow / progress.stats.life, BLOW_LIMIT, "%s / %s" % [id, move.display_name])


## O mesmo para os generais, com o reforço deles e o Frost, que já entra no golpe seguinte.
func test_no_general_blow_takes_more_than_the_limit() -> void:
	for id: StringName in HEROES:
		for phase: EnemyPhaseData in _general(id).phases:
			for i: int in phase.moves.size():
				var move: EnemyMoveData = phase.moves[i]
				var before: EnemyMoveData = phase.moves[i - 1]
				var blow: float = maxf(move.life_ratio, move.punished_life_ratio) * before.rally_multiplier
				if before.ailment != null:
					blow *= before.ailment.taken_multiplier
				assert_lte(blow, BLOW_LIMIT, "%s / %s" % [id, move.display_name])
				# Aviso de golpe forte, e quem perde um turno não leva o golpe forte parado.
				assert_eq(move.is_heavy, move.life_ratio >= 0.3, move.display_name)
				if before.ailment != null and before.ailment.skips_turn:
					assert_false(move.is_heavy, "%s logo depois de atordoar" % move.display_name)
