extends GutTest
## O que os nós da árvore mudam na luta. Sem nenhum aceso, tudo continua como antes.

const Type := BattleEvent.Type
const HEROES: Array[String] = ["binga", "dodo", "daniel", "gustavo", "serginho", "rael", "mauricio", "anderson", "pedro"]

var _config: CampaignConfig = load("res://data/campaign_config.tres")


## Um herói no nível 20, que sabe tudo, com tantos nós de um ramo acesos.
func _progress(hero_id: String, branch_id: String = "", lit: int = 4) -> HeroProgress:
	var base: HeroBattleData = (load("res://data/heroes/%s.tres" % hero_id) as HeroData).battle
	var progress := HeroProgress.new(base, _config)
	progress.level = _config.max_level()
	for skill: SkillData in base.later_skills:
		progress.learn(skill)
	for fusion: FusionData in base.fusions:
		progress.learn(fusion.result)
	for branch: TreeBranchData in base.tree_branches:
		for i: int in lit if branch.id == StringName("%s_%s" % [hero_id, branch_id]) else 0:
			progress.tree.light(branch)
	return progress


func _battle(progress: HeroProgress, enemies: int = 1, power: float = 20.0) -> Battle:
	var config: CombatConfig = (load("res://data/combat_config.tres") as CombatConfig).duplicate()
	config.min_variation = 1.0
	config.max_variation = 1.0
	var hero: HeroBattleData = progress.stats.duplicate()
	hero.skills = [] as Array[SkillData]
	for skill: SkillData in progress.known_skills():
		hero.skills.append(progress.tree.improved(skill))
	var move := EnemyMoveData.new()
	move.id = &"golpe"
	move.power = power
	var foes: Array[EnemyData] = []
	for i: int in enemies:
		var enemy := EnemyData.new()
		enemy.life = 3000.0
		enemy.attack = 20.0
		enemy.defense = 10.0
		enemy.moves = [move] as Array[EnemyMoveData]
		foes.append(enemy)
	var rng := RandomNumberGenerator.new()
	rng.seed = 4
	var battle := Battle.new(hero, {}, foes, load("res://data/modes/aventura.tres"), config, rng)
	battle.start()
	return battle


func _use(battle: Battle, id: StringName, target: int = 0) -> Array[BattleEvent]:
	var skill: SkillData = battle.hero.data.basic_attack
	for known: SkillData in battle.hero.data.skills:
		if known.id == id:
			skill = known
	return battle.act(BattleAction.use_skill(skill, target))


func _count(events: Array[BattleEvent], type: Type) -> int:
	return events.filter(func(event: BattleEvent) -> bool: return event.type == type).size()


func _lost(battle: Battle, target: int = 0) -> float:
	return battle.enemies[target].max_life - battle.enemies[target].life


func test_every_branch_lights_to_the_end(hero_id: String = use_parameters(HEROES)) -> void:
	var branches: Array[TreeBranchData] = _progress(hero_id).tree.branches()
	assert_eq(branches.size(), 3)
	for branch: TreeBranchData in branches:
		assert_eq(branch.nodes.size(), _config.tree.node_costs.size(), branch.id)
		var progress: HeroProgress = _progress(hero_id, String(branch.id).trim_prefix(hero_id + "_"))
		assert_eq(progress.tree.lit_in(branch), 4, branch.id)
		assert_same(progress.tree.leading_branch(), branch)


func test_every_node_changes_something_that_exists(hero_id: String = use_parameters(HEROES)) -> void:
	var known: Array[SkillData] = _progress(hero_id).known_skills()
	known.append(_progress(hero_id).stats.basic_attack)
	for skill: SkillData in known.duplicate():
		known.append_array(skill.variants)
	if _progress(hero_id).stats.deck != null:
		for card: CardData in _progress(hero_id).stats.deck.cards:
			known.append(card.skill)
	for branch: TreeBranchData in _progress(hero_id).tree.branches():
		for node: TreeNodeData in branch.nodes:
			# Qualquer campo de regra diferente do que um nó novo teria.
			var plain := TreeNodeData.new()
			var texts: Array[String] = ["script", "display_name", "short_name", "icon", "before", "after", "needed_skill", "changes", "sheet_changes"]
			var changes_rule: bool = plain.get_property_list().any(func(property: Dictionary) -> bool:
				var is_own: bool = property.usage & PROPERTY_USAGE_SCRIPT_VARIABLE and property.usage & PROPERTY_USAGE_STORAGE
				return is_own and property.name not in texts and node.get(property.name) != plain.get(property.name)
			)
			changes_rule = changes_rule or not node.sheet_changes.is_empty()
			assert_true(changes_rule or not node.changes.is_empty(), node.display_name)
			assert_true(node.needed_skill == null or node.needed_skill in known, node.display_name)
			for change: SkillChange in node.changes:
				assert_true(change.skill in known, "%s: %s" % [node.display_name, change.skill.id])
				var copy: SkillData = change.skill.duplicate()
				change.apply_to(copy)
				if change.property == "":
					assert_ne(copy.description, change.skill.description, node.display_name)
					continue
				var path := NodePath(change.property)
				assert_ne(copy.get_indexed(path), change.skill.get_indexed(path), "%s: %s" % [node.display_name, change.property])


func test_flood_keeps_each_target_wet_once() -> void:
	var battle: Battle = _battle(_progress("binga", "agua"), 2)
	battle.enemies[0].statuses.append(&"encharcado")
	battle.enemies[1].statuses.append(&"encharcado")
	var events: Array[BattleEvent] = _use(battle, &"faisca")
	var first: float = _lost(battle)
	assert_eq(_count(events, Type.STATUS_SPARED), 1)
	assert_true(&"encharcado" in battle.enemies[0].statuses)
	_use(battle, &"faisca")
	assert_almost_eq(_lost(battle), first * 2.0, 0.01, "as duas em dobro")
	assert_false(&"encharcado" in battle.enemies[0].statuses)
	_use(battle, &"faisca", 1)
	assert_true(&"encharcado" in battle.enemies[1].statuses, "vale uma vez para cada um")


func test_other_spells_dry_the_target_even_with_the_flood() -> void:
	var battle: Battle = _battle(_progress("binga", "agua"))
	battle.enemies[0].statuses.append(&"encharcado")
	_use(battle, &"tanque_cheio")
	assert_false(&"encharcado" in battle.enemies[0].statuses)


func test_chain_reaction_splashes_half() -> void:
	for lit: int in [3, 4]:
		var battle: Battle = _battle(_progress("binga", "fogo", lit), 3, 1.0)
		_use(battle, &"bituca_acesa")
		for i: int in 3:
			battle.act(BattleAction.defend())
		assert_gt(_lost(battle), 0.0)
		for other: int in [1, 2]:
			assert_almost_eq(_lost(battle, other), _lost(battle) * (0.5 if lit == 4 else 0.0), 0.01)


func test_chain_reaction_can_end_the_fight() -> void:
	var battle: Battle = _battle(_progress("binga", "fogo"), 2, 1.0)
	battle.enemies[0].life = 1.0
	battle.enemies[1].life = 1.0
	_use(battle, &"bituca_acesa")
	var events: Array[BattleEvent] = battle.act(BattleAction.defend())
	events.append_array(battle.act(BattleAction.defend()) if battle.outcome == Battle.Outcome.ONGOING else [] as Array[BattleEvent])
	events.append_array(battle.act(BattleAction.defend()) if battle.outcome == Battle.Outcome.ONGOING else [] as Array[BattleEvent])
	assert_eq(battle.outcome, Battle.Outcome.VICTORY)
	assert_eq(events.back().type, Type.FINISHED)
	assert_eq(_count(events, Type.DEATH), 2)


func test_first_use_is_free_once_a_fight() -> void:
	for case: Array in [["binga", "posto", &"reabastecer"], ["daniel", "conexao", &"lag"]]:
		var battle: Battle = _battle(_progress(case[0], case[1]), 1, 1.0)
		_use(battle, case[2])
		assert_eq(battle.actions_left, 2, "%s: de graça" % case[0])
		if case[0] == "binga":
			_use(battle, case[2])
			assert_eq(battle.actions_left, 1, "a segunda gasta")
		var plain: Battle = _battle(_progress(case[0], case[1], 3), 1, 1.0)
		_use(plain, case[2])
		assert_eq(plain.actions_left, 1, "sem a Maestria, gasta")


func test_refill_also_heals() -> void:
	var battle: Battle = _battle(_progress("binga", "posto", 3))
	battle.hero.life = 10.0
	battle.hero.magic = 0
	_use(battle, &"reabastecer")
	assert_eq(battle.hero.magic, 26)
	assert_almost_eq(battle.hero.life, 10.0 + battle.hero.max_life * 0.01, 0.01)


func test_zero_grade_gives_authority_back_only_on_the_weak() -> void:
	for ratio: float in [0.31, 0.3]:
		var battle: Battle = _battle(_progress("dodo", "rigor"))
		battle.hero.gauge = 3
		battle.enemies[0].life = battle.enemies[0].max_life * ratio
		_use(battle, &"reprovado")
		assert_eq(battle.hero.gauge, 2 if ratio == 0.3 else 0)


func test_shield_holds_more_and_gives_authority_at_once() -> void:
	var lost: Array[float] = []
	for lit: int in [0, 4]:
		var battle: Battle = _battle(_progress("dodo", "paciencia", lit))
		battle.act(BattleAction.defend())
		assert_eq(battle.hero.gauge, 1 if lit == 4 else 0, "antes do golpe")
		battle.act(BattleAction.defend())
		lost.append(battle.hero.max_life - battle.hero.life)
	assert_almost_eq(lost[1] / lost[0], 0.43 / 0.45, 0.001)


func test_the_first_blow_does_not_pay_the_shield_again() -> void:
	var gained: Array[int] = []
	for enemies: int in [1, 2]:
		var battle: Battle = _battle(_progress("dodo", "paciencia"), enemies, 1.0)
		battle.act(BattleAction.defend())
		battle.act(BattleAction.defend())
		gained.append(battle.hero.gauge)
	assert_eq(gained, [1, 2] as Array[int], "defender duas vezes não rende duas, e o segundo golpe paga")


func test_shield_with_authority_waits_for_the_blow() -> void:
	var battle: Battle = _battle(_progress("dodo", "paciencia"))
	battle.hero.gauge = 1
	battle.act(BattleAction.defend())
	assert_eq(battle.hero.gauge, 1)
	battle.act(BattleAction.defend())
	assert_eq(battle.hero.gauge, 2)


func test_oral_exam_weakens_only_the_next_blow() -> void:
	var blows: Array[float] = []
	for lit: int in [3, 4]:
		var battle: Battle = _battle(_progress("dodo", "turma", lit))
		battle.hero.gauge = 5
		_use(battle, &"prova_surpresa")
		for turn: int in 2:
			var life: float = battle.hero.life
			while battle.turn == turn + 1:
				_use(battle, &"espadada")
			blows.append(life - battle.hero.life)
	assert_almost_eq(blows[2] / blows[0], 0.95, 0.001)
	assert_almost_eq(blows[3], blows[1], 0.001)


func test_full_guild_holds_three_weaker_spirits() -> void:
	var three: Battle = _battle(_progress("daniel", "guilda"), 1, 1.0)
	three.hero.magic = 60
	_use(three, &"raid")
	assert_eq(three.hero.summons.size(), 3)
	var two: Battle = _battle(_progress("daniel", "guilda", 3), 1, 1.0)
	two.hero.magic = 60
	_use(two, &"raid")
	assert_eq(two.hero.summons.size(), 2)
	assert_almost_eq(three.hero.summons[0].data.power, two.hero.summons[0].data.power * 0.7, 0.001)


func test_cool_head_loses_one_action_and_not_the_turn() -> void:
	for lit: int in [3, 4]:
		var battle: Battle = _battle(_progress("daniel", "tilt", lit))
		battle.hero.gauge = 95
		_use(battle, &"atacar")
		var events: Array[BattleEvent] = _use(battle, &"atacar")
		assert_eq(_count(events, Type.KEPT_COOL), 1 if lit == 4 else 0)
		assert_eq(_count(events, Type.TURN_LOST), 0 if lit == 4 else 1)
		if lit == 4:
			assert_eq(battle.actions_left, 1)
			_use(battle, &"atacar")
			assert_eq(battle.actions_left, 2, "só um turno")


func test_deep_breath_leaves_some_tilt() -> void:
	var battle: Battle = _battle(_progress("daniel", "tilt", 3))
	battle.hero.gauge = 80
	_use(battle, &"respira_fundo")
	assert_eq(battle.hero.gauge, 10)


func test_the_sheet_of_the_file_never_changes() -> void:
	for case: Array in [["serginho", "estoque", "gauge", "maximum", 6, 7], ["rael", "ferida", "marks", "maximum", 5, 6], ["anderson", "manutencao", "lab", "maximum", 2, 3]]:
		var progress: HeroProgress = _progress(case[0], case[1])
		var base: HeroBattleData = (load("res://data/heroes/%s.tres" % case[0]) as HeroData).battle
		assert_eq(progress.stats.get(case[2]).get(case[3]), case[5], case[0])
		assert_eq(base.get(case[2]).get(case[3]), case[4], case[0])
		progress.tree.reset()
		assert_eq(progress.stats.get(case[2]).get(case[3]), case[4], case[0])


## Força o rumo da próxima flecha.
func _aim(battle: Battle, is_straight: bool) -> void:
	battle.hero.steady_shots = 0
	battle.hero._next_is_straight = is_straight


func test_a_straight_arrow_after_a_crooked_one_hits_harder() -> void:
	var battle: Battle = _battle(_progress("gustavo", "pontaria"), 1, 1.0)
	_aim(battle, true)
	_use(battle, &"flechada")
	var plain: float = _lost(battle)
	_aim(battle, false)
	_use(battle, &"flechada")
	_aim(battle, true)
	assert_eq(battle.hero.aim(), BattleHero.Aim.STRONG, "a mira já avisa")
	var before: float = _lost(battle)
	_use(battle, &"flechada")
	assert_almost_eq((_lost(battle) - before) / plain, 1.2, 0.001)
	_aim(battle, true)
	before = _lost(battle)
	_use(battle, &"flechada")
	assert_almost_eq(_lost(battle) - before, plain, 0.01, "só uma")


func test_the_collectors_also_hit_the_enemy() -> void:
	for lit: int in [3, 4]:
		var battle: Battle = _battle(_progress("gustavo", "calote", lit), 1, 1.0)
		battle.hero.gauge = 90
		var events: Array[BattleEvent] = _use(battle, &"pega_emprestado")
		assert_eq(_count(events, Type.LIFE_CHARGED), 1)
		assert_eq(_lost(battle) > 0.0, lit == 4)


## A conta estoura no meio do golpe dele: quem batia cai, e a luta acaba uma vez só.
func test_the_collectors_can_end_the_fight_in_the_enemy_turn() -> void:
	var battle: Battle = _battle(_progress("gustavo", "calote"), 1, 60.0)
	_use(battle, &"fiador")
	battle.hero.gauge = 99
	battle.enemies[0].life = 1.0
	var events: Array[BattleEvent] = _use(battle, &"agora_vai")
	assert_eq(battle.outcome, Battle.Outcome.VICTORY)
	assert_eq(_count(events, Type.FINISHED), 1)
	assert_eq(events.back().type, Type.FINISHED)
	assert_eq(_count(events, Type.DEATH), 1)


func test_owing_little_softens_the_blows() -> void:
	var lost: Array[float] = []
	for gauge: int in [29, 30]:
		var battle: Battle = _battle(_progress("gustavo", "fuga"))
		battle.hero.gauge = gauge
		var life: float = battle.hero.life
		_use(battle, &"agora_vai")
		_use(battle, &"agora_vai")
		lost.append(life - battle.hero.life)
	assert_almost_eq(lost[0] / lost[1], 0.97, 0.001)


func test_the_tag_works_twice() -> void:
	var battle: Battle = _battle(_progress("serginho", "preco"), 1, 1.0)
	_use(battle, &"estiletada")
	var plain: float = _lost(battle)
	_use(battle, &"etiqueta")
	var hits: Array[float] = []
	for i: int in 3:
		var before: float = _lost(battle)
		_use(battle, &"estiletada")
		hits.append((_lost(battle) - before) / plain)
	assert_almost_eq(hits[0], 2.0, 0.001)
	assert_almost_eq(hits[1], 1.5, 0.001)
	assert_almost_eq(hits[2], 1.0, 0.001)


func test_a_new_tag_is_whole_again() -> void:
	var battle: Battle = _battle(_progress("serginho", "preco"), 1, 1.0)
	_use(battle, &"etiqueta")
	_use(battle, &"estiletada")
	_use(battle, &"etiqueta")
	assert_true(battle.enemies[0].worn_statuses.is_empty())


func test_the_pile_leaves_two_cans() -> void:
	var battle: Battle = _battle(_progress("serginho", "estoque"), 1, 1.0)
	battle.hero.gauge = 7
	_use(battle, &"pilha_de_refri")
	assert_eq(battle.hero.gauge, 2)


func test_hiding_makes_the_next_blow_stronger() -> void:
	var battle: Battle = _battle(_progress("serginho", "corredor"), 1, 1.0)
	_use(battle, &"estiletada")
	var plain: float = _lost(battle)
	var events: Array[BattleEvent] = _use(battle, &"pega_no_fundo")
	assert_eq(_count(events, Type.BOOST_ADDED), 1)
	events = _use(battle, &"estiletada")
	assert_eq(_count(events, Type.BOOST_ENDED), 1)
	assert_almost_eq((_lost(battle) - plain) / plain, 1.25, 0.001)
	_use(battle, &"estiletada")
	assert_almost_eq(_lost(battle) / plain, 3.25, 0.001)


func test_the_warm_engine_keeps_one_rotation() -> void:
	var battle: Battle = _battle(_progress("rael", "motor"), 1, 1.0)
	_use(battle, &"puxar_a_corda")
	assert_eq(battle.hero.exposure, 0.0)
	_use(battle, &"corte_serrado")
	assert_eq(battle.hero.gauge, 1)


func test_the_second_wind_comes_once() -> void:
	var battle: Battle = _battle(_progress("rael", "coracao"), 1, 10.0)
	assert_eq(_count(battle.act(BattleAction.defend()), Type.SECOND_WIND), 0)
	battle.act(BattleAction.defend())
	battle.hero.life = battle.hero.max_life * 0.3
	battle.act(BattleAction.defend())
	var before: float = battle.hero.life
	var events: Array[BattleEvent] = battle.act(BattleAction.defend())
	assert_eq(_count(events, Type.SECOND_WIND), 1)
	assert_eq(battle.hero.gauge, 3)
	assert_gt(battle.hero.life, before)
	battle.act(BattleAction.defend())
	assert_eq(_count(battle.act(BattleAction.defend()), Type.SECOND_WIND), 0)


func test_the_sentence_leaves_two_years() -> void:
	var battle: Battle = _battle(_progress("mauricio", "sentenca"), 1, 1.0)
	battle.enemies[0].marks = 10
	_use(battle, &"sentenca")
	assert_eq(battle.enemies[0].marks, 2)


func test_a_long_sentence_weighs_on_the_enemy() -> void:
	var lost: Array[float] = []
	for marks: int in [8, 7]:
		var battle: Battle = _battle(_progress("mauricio", "processo"))
		battle.enemies[0].marks = marks
		battle.act(BattleAction.defend())
		battle.act(BattleAction.defend())
		lost.append(battle.hero.max_life - battle.hero.life)
	assert_almost_eq(lost[0] / lost[1], 0.96, 0.001)


func test_the_first_lost_turn_pays_magic_once() -> void:
	var battle: Battle = _battle(_progress("mauricio", "gabinete"), 1, 1.0)
	var gains: Array[int] = []
	for i: int in 3:
		battle.hero.magic = 20
		_use(battle, &"prisao_preventiva")
		var before: int = battle.hero.magic
		battle.act(BattleAction.defend())
		gains.append(battle.hero.magic - before)
		battle.act(BattleAction.defend())
		battle.act(BattleAction.defend())
	assert_eq(gains, [6, 0, 0] as Array[int])


func _use_way(battle: Battle, id: StringName) -> Array[BattleEvent]:
	for skill: SkillData in battle.hero.data.skills:
		for way: SkillData in skill.variants:
			if way.id == id:
				return battle.act(BattleAction.use_skill(way, 0))
	return []


func test_a_different_formula_hits_harder() -> void:
	var ratios: Array[float] = []
	for first: StringName in [&"arremessar_verde", &"arremessar_azul"]:
		var battle: Battle = _battle(_progress("anderson", "arremesso"), 1, 1.0)
		_use_way(battle, first)
		battle.hero.inks.fill(2)
		var before: float = _lost(battle)
		_use_way(battle, &"arremessar_azul")
		ratios.append(_lost(battle) - before)
	# A primeira luta ainda leva o veneno, que não muda com a mistura.
	assert_gt(ratios[0], ratios[1] * 1.06)


func test_the_steel_liver_only_loses_the_oldest() -> void:
	for lit: int in [3, 4]:
		var battle: Battle = _battle(_progress("anderson", "dose", lit), 1, 1.0)
		var overdoses: int = 0
		for id: StringName in [&"beber_verde", &"beber_azul", &"beber_azul", &"beber_vermelha"]:
			battle.hero.inks.fill(2)
			for active: ActiveDrink in battle.hero.drinks:
				active.turns_left = 3
			overdoses += _count(_use_way(battle, id), Type.OVERDOSE)
		assert_eq(overdoses, 0 if lit == 4 else 1)
		if lit == 4:
			assert_eq(battle.hero.doses(), 3)
			assert_false(battle.hero.drinks.any(func(active: ActiveDrink) -> bool: return active.data.status == &"formula_verde"))


func test_the_big_tank_starts_full() -> void:
	assert_eq(_battle(_progress("anderson", "manutencao")).hero.inks, [3, 3, 3] as Array[int])


func _card(id: String) -> CardData:
	return load("res://data/cards/%s.tres" % id)


func _play(battle: Battle, id: String) -> Array[BattleEvent]:
	battle.hero.hand.cards[0] = _card(id)
	return battle.act(BattleAction.use_skill(battle.hero.data.basic_attack, 0, 0))


func test_the_personal_record_makes_the_triple_stronger() -> void:
	var battle: Battle = _battle(_progress("pedro", "forca"), 1, 1.0)
	_play(battle, "vermelha")
	var plain: float = _lost(battle)
	_play(battle, "vermelha")
	_play(battle, "vermelha")
	assert_almost_eq(_lost(battle) / plain, 4.2, 0.001)
	assert_almost_eq(battle.hero.data.card_skill(_card("vermelha")).power, _card("vermelha").skill.power * 1.04, 0.001)


func test_the_circuit_boosts_the_card_after_the_sequence() -> void:
	var battle: Battle = _battle(_progress("pedro", "serie"), 1, 1.0)
	_play(battle, "vermelha")
	var plain: float = _lost(battle)
	_play(battle, "amarela")
	assert_eq(_count(_play(battle, "azul"), Type.BOOST_ADDED), 1)
	var before: float = _lost(battle)
	assert_eq(_count(_play(battle, "vermelha"), Type.BOOST_ENDED), 1)
	assert_almost_eq((_lost(battle) - before) / plain, 1.12, 0.001)


func test_the_blue_triple_heals() -> void:
	var battle: Battle = _battle(_progress("pedro", "folego"), 1, 1.0)
	battle.hero.life = 10.0
	assert_eq(_count(_play(battle, "azul"), Type.HEAL), 0)
	_play(battle, "azul")
	var before: float = battle.hero.life
	_play(battle, "azul")
	assert_almost_eq(battle.hero.life, before + battle.hero.max_life * 0.05, 0.01)
