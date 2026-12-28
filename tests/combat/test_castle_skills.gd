extends GutTest
## A última habilidade de cada herói, aprendida nas entradas do castelo. Todas valem uma vez por luta.

const Type := BattleEvent.Type


func _move(power: float) -> EnemyMoveData:
	var move := EnemyMoveData.new()
	move.id = &"golpe"
	move.power = power
	return move


func _battle(hero_id: String, count: int = 1, power: float = 20.0) -> Battle:
	var config: CombatConfig = (load("res://data/combat_config.tres") as CombatConfig).duplicate()
	config.min_variation = 1.0
	config.max_variation = 1.0
	var data: HeroBattleData = (load("res://data/heroes/%s.tres" % hero_id) as HeroData).battle.duplicate()
	data.skills = data.skills + data.later_skills
	var enemies: Array[EnemyData] = []
	for i: int in count:
		var enemy := EnemyData.new()
		enemy.life = 2000.0
		enemy.attack = 20.0
		enemy.defense = 10.0
		enemy.moves = [_move(power)] as Array[EnemyMoveData]
		enemies.append(enemy)
	var rng := RandomNumberGenerator.new()
	rng.seed = 4
	var battle := Battle.new(data, {}, enemies, load("res://data/modes/aventura.tres"), config, rng)
	battle.start()
	return battle


func _skill(id: String) -> SkillData:
	return load("res://data/skills/%s.tres" % id)


func _use(battle: Battle, id: String, target: int = 0, card: int = 0) -> Array[BattleEvent]:
	var action := BattleAction.use_skill(_skill(id), target, card)
	assert_true(battle.is_valid(action), id)
	return battle.act(action)


func _can_use(battle: Battle, id: String) -> bool:
	return battle.is_valid(BattleAction.use_skill(_skill(id), 0))


func _of(events: Array[BattleEvent], type: Type) -> Array:
	return events.filter(func(event: BattleEvent) -> bool: return event.type == type)


func _keys(events: Array[BattleEvent], type: Type) -> Array:
	return _of(events, type).map(func(event: BattleEvent) -> StringName: return event.key)


func _end_turn(battle: Battle) -> Array[BattleEvent]:
	var events: Array[BattleEvent] = []
	var now: int = battle.turn
	while battle.turn == now and battle.outcome == Battle.Outcome.ONGOING:
		events.append_array(battle.act(BattleAction.defend()))
	return events


func _damages(events: Array[BattleEvent], target: int) -> Array:
	return _of(events, Type.DAMAGE).filter(func(event: BattleEvent) -> bool: return event.target == target)


func test_last_skills_work_once_per_battle() -> void:
	var last: Dictionary[String, String] = {
		"dodo": "professor_titular", "binga": "completa_ai", "daniel": "conta_smurf", "gustavo": "flecha_perdida",
		"serginho": "fim_de_expediente", "rael": "deu_match", "mauricio": "pena_perpetua", "anderson": "coquetel_cmyk",
		"pedro": "ate_a_falha",
	}
	for hero: String in last:
		var battle := _battle(hero)
		assert_eq(battle.hero.data.later_skills.back(), _skill(last[hero]), hero)
		assert_true(_skill(last[hero]).is_once_per_battle, hero)
		_use(battle, last[hero])
		_end_turn(battle)
		_end_turn(battle)
		battle.hero.magic = battle.hero.data.magic
		assert_false(_can_use(battle, last[hero]), hero)


func test_tenured_teacher_spends_no_authority_for_two_turns() -> void:
	var battle := _battle("dodo")
	assert_false(_can_use(battle, "reprovado"), "sem Autoridade")
	_use(battle, "professor_titular")
	_use(battle, "reprovado")
	var before: int = battle.hero.gauge
	_use(battle, "reprovado")
	assert_eq(battle.hero.gauge, before)
	_end_turn(battle)
	battle.hero.gauge = 0
	assert_false(_can_use(battle, "reprovado"), "acabou")


func test_tenured_teacher_keeps_the_strength_of_whoever_spends_everything() -> void:
	var battle := _battle("dodo")
	_use(battle, "professor_titular")
	battle.hero.gauge = 5
	battle.hero.life = 10.0
	_use(battle, "recreio")
	assert_almost_eq(battle.hero.life, 10.0 + battle.hero.max_life * _skill("recreio").heal_per_gauge * 5, 20.0)
	assert_gte(battle.hero.gauge, 5, "não zerou")


func test_fill_it_up_spends_all_the_magic_and_grows_with_it() -> void:
	var full := _battle("binga")
	var strong: float = _damages(_use(full, "completa_ai"), 0)[0].amount
	assert_eq(full.hero.magic, 0)
	var low := _battle("binga")
	low.hero.magic = 10
	assert_lt(_damages(_use(low, "completa_ai"), 0)[0].amount as float, strong)
	var wet := _battle("binga")
	wet.enemies[0].statuses.append(&"encharcado")
	assert_almost_eq(_damages(_use(wet, "completa_ai"), 0)[0].amount as float, strong * 2.0, 0.01)
	var dry := _battle("binga")
	dry.hero.magic = _skill("completa_ai").magic_cost - 1
	assert_false(_can_use(dry, "completa_ai"), "tem um mínimo")


func test_smurf_fills_the_tilt_without_losing_turns() -> void:
	var battle := _battle("daniel")
	_use(battle, "conta_smurf")
	assert_eq(battle.hero.gauge, battle.hero.data.gauge.maximum)
	assert_eq(_of(_end_turn(battle), Type.TURN_LOST).size(), 0)
	assert_eq(battle.hero.gauge, battle.hero.data.gauge.maximum, "continua no talo")
	assert_eq(_of(_end_turn(battle), Type.TURN_LOST).size(), 0)
	assert_eq(_of(_end_turn(battle), Type.TURN_LOST).size(), 1, "acabou a proteção")


func test_lost_arrow_jumps_six_times() -> void:
	var alone := _battle("gustavo")
	var events := _use(alone, "flecha_perdida")
	assert_eq(_damages(events, 0).size(), 6)
	assert_eq(_of(events, Type.RICOCHET).size(), 5)
	var group := _battle("gustavo", 3)
	events = _use(group, "flecha_perdida", 1)
	for i: int in 3:
		assert_eq(_damages(events, i).size(), 2)
	assert_eq(_damages(events, 1)[0], _of(events, Type.DAMAGE)[0], "começa no escolhido")


func test_lost_arrow_skips_the_fallen_and_stops_with_nobody_left() -> void:
	var battle := _battle("gustavo", 2)
	battle.enemies[0].life = 1.0
	var events := _use(battle, "flecha_perdida")
	assert_eq(_damages(events, 0).size(), 1)
	assert_eq(_damages(events, 1).size(), 5)
	battle = _battle("gustavo", 2)
	battle.enemies[0].life = 1.0
	battle.enemies[1].life = 1.0
	events = _use(battle, "flecha_perdida")
	assert_eq(_of(events, Type.DAMAGE).size(), 2)
	assert_eq(battle.outcome, Battle.Outcome.VICTORY)


func test_end_of_shift_dodges_every_blow_and_what_comes_with_it() -> void:
	var battle := _battle("serginho", 2)
	var move: EnemyMoveData = battle.enemies[0].data.moves[0]
	move.ailment = AilmentData.new()
	move.ailment.status = &"tonto"
	move.ailment.turns = 2
	move.coin_ratio = 0.5
	move.magic_drain = 5
	battle.purse = 100
	_use(battle, "fim_de_expediente")
	assert_eq(battle.hero.gauge, battle.hero.data.gauge.maximum)
	var life: float = battle.hero.life
	var magic: int = battle.hero.magic
	var events := battle.act(BattleAction.use_skill(battle.hero.data.basic_attack, 0))
	assert_eq(_of(events, Type.DODGED).size(), 2)
	assert_eq(battle.hero.life, life)
	assert_eq(battle.hero.magic, magic)
	assert_eq(battle.purse, 100)
	assert_true(battle.hero.ailments.is_empty())
	assert_gt(_damages(_end_turn(battle), BattleEvent.HERO).size(), 0, "só naquele turno")


func test_match_takes_the_turn_and_opens_five_marks() -> void:
	var battle := _battle("rael")
	var events := _use(battle, "deu_match")
	assert_eq(battle.enemies[0].marks, 5)
	assert_eq(_of(events, Type.INTENT_BLOCKED).size(), 1)
	assert_eq(_of(_end_turn(battle), Type.TURN_SKIPPED).size(), 1)


func test_life_sentence_fills_the_penalty_and_the_next_verdict_keeps_it() -> void:
	var battle := _battle("mauricio")
	_use(battle, "pena_perpetua")
	assert_eq(battle.enemies[0].marks, 10)
	battle.hero.magic = battle.hero.data.magic
	var events := _use(battle, "sentenca")
	assert_eq(battle.enemies[0].marks, 10)
	assert_eq(_keys(events, Type.BOOST_ENDED), [&"pena_perpetua"])
	battle.hero.magic = battle.hero.data.magic
	_use(battle, "sentenca")
	assert_eq(battle.enemies[0].marks, 0, "só a primeira")


func test_cocktail_drinks_all_three_outside_the_dose_limit() -> void:
	var battle := _battle("anderson")
	var inks: Array[int] = battle.hero.inks.duplicate()
	_use(battle, "coquetel_cmyk")
	assert_eq(battle.hero.inks, inks, "não gasta tinta")
	assert_eq(battle.hero.drinks.size(), 3)
	assert_eq(battle.hero.doses(), 0)
	assert_gt(battle.hero.attack(), battle.hero.data.attack)
	assert_gt(battle.hero.defense(), battle.hero.data.defense)
	assert_eq(_of(_use(battle, "beber_vermelha"), Type.OVERDOSE).size(), 0)
	assert_eq(battle.hero.doses(), 1)


func test_cocktail_matches_the_formulas_he_already_drinks() -> void:
	var drinks: Array[DrinkData] = _skill("coquetel_cmyk").extra_drinks
	var ways: Array[String] = ["beber_vermelha", "beber_azul", "beber_verde"]
	for i: int in ways.size():
		var drink: DrinkData = _skill(ways[i]).drink
		assert_eq(drinks[i].status, drink.status)
		assert_eq(drinks[i].turns, drink.turns)
		assert_eq(drinks[i].attack_multiplier, drink.attack_multiplier)
		assert_eq(drinks[i].defense_multiplier, drink.defense_multiplier)
		assert_eq(drinks[i].heal_ratio, drink.heal_ratio)


func test_until_failure_plays_until_a_colour_repeats() -> void:
	var battle := _battle("pedro")
	var held: Array[CardData] = battle.hero.hand.cards.duplicate()
	var played: Array = _keys(_use(battle, "ate_a_falha"), Type.CARD_PLAYED)
	assert_between(played.size(), 2, 4)
	assert_eq(played.count(played.back()), 2, "a última repete")
	assert_does_not_have(played.slice(0, -1).filter(func(id: StringName) -> bool: return played.slice(0, -1).count(id) > 1), true)
	assert_eq(battle.hero.hand.cards, held, "a mão fica")
