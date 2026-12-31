extends GutTest
## O que os nós da árvore mudam na luta. Sem nenhum aceso, tudo continua como antes.

const Type := BattleEvent.Type
const HEROES: Array[String] = ["binga", "dodo", "daniel"]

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
	for branch: TreeBranchData in _progress(hero_id).tree.branches():
		for node: TreeNodeData in branch.nodes:
			var changes_rule: bool = (
				node.magic_change != 0 or node.defend_cut > 0.0 or node.gauge_when_defending > 0 or node.full_gauge_costs_action
				or node.free_first_skill != null or node.sparing_skill != null
			)
			assert_true(changes_rule or not node.changes.is_empty(), node.display_name)
			assert_true(node.needed_skill == null or node.needed_skill in known, node.display_name)
			for change: SkillChange in node.changes:
				assert_true(change.skill in known, "%s: %s" % [node.display_name, change.skill.id])
				var copy: SkillData = change.skill.duplicate()
				change.apply_to(copy)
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
