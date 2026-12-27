extends GutTest
## A habilidade que cada herói aprende na rota da região 4.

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


func test_recess_heals_for_each_point_spent() -> void:
	var battle := _battle("dodo")
	assert_false(_can_use(battle, "recreio"), "sem Autoridade")
	battle.hero.gauge = 3
	battle.hero.life = 20.0
	var skill: SkillData = _skill("recreio")
	var events := _use(battle, "recreio")
	assert_almost_eq(battle.hero.life, 20.0 + battle.hero.max_life * skill.heal_per_gauge * 3, 0.01)
	assert_eq(battle.hero.gauge, 0)
	assert_eq(_of(events, Type.HEAL).size(), 1)


func test_butt_explodes_at_the_end_of_the_next_turn() -> void:
	var battle := _battle("binga")
	_use(battle, "bituca_acesa")
	assert_false(_can_use(battle, "bituca_acesa"), "uma por alvo")
	assert_eq(_of(_end_turn(battle), Type.CURSE_HURT).size(), 0, "ainda não")
	var events := _end_turn(battle)
	assert_eq(_keys(events, Type.CURSE_HURT), [&"bituca_acesa"])
	assert_has(_keys(events, Type.CURSE_ENDED), &"bituca_acesa")
	assert_eq(_of(_end_turn(battle), Type.CURSE_HURT).size(), 0, "uma vez só")
	assert_true(_can_use(battle, "bituca_acesa"))


func test_butt_doubles_and_dries_whoever_is_soaked() -> void:
	var dry := _battle("binga")
	_use(dry, "bituca_acesa")
	_end_turn(dry)
	var plain: float = _of(_end_turn(dry), Type.CURSE_HURT)[0].amount
	var wet := _battle("binga")
	_use(wet, "bituca_acesa")
	_end_turn(wet)
	_use(wet, "jato")
	assert_almost_eq(_of(_end_turn(wet), Type.CURSE_HURT)[0].amount as float, plain * 2.0, 0.01)
	assert_does_not_have(wet.enemies[0].statuses, &"encharcado")


func test_butt_can_win_the_battle() -> void:
	var battle := _battle("binga")
	_use(battle, "bituca_acesa")
	_end_turn(battle)
	battle.enemies[0].life = 1.0
	var events := _end_turn(battle)
	assert_eq(battle.outcome, Battle.Outcome.VICTORY)
	assert_eq(events[-1].type, Type.FINISHED)


func test_possession_takes_the_oldest_spirit_and_strengthens_only_him() -> void:
	var battle := _battle("daniel")
	assert_false(_can_use(battle, "incorporar"), "sem espírito")
	var plain: float = _of(_use(battle, "atacar"), Type.DAMAGE)[0].amount
	var ghost: float = _of(_use(battle, "invocar"), Type.DAMAGE)[0].amount
	_use(battle, "invocar")
	var actions: int = battle.actions_left
	var events := _use(battle, "incorporar")
	assert_eq(battle.actions_left, actions, "não gasta ação")
	assert_eq(battle.hero.summons.size(), 1)
	assert_eq(battle.hero.summons[0].turns_left, 3, "ficou o mais novo")
	assert_eq(_keys(events, Type.DRINK_ADDED), [&"incorporado"])
	battle.hero.gauge = 0
	events = _use(battle, "atacar")
	assert_almost_eq(_of(events, Type.DAMAGE)[0].amount as float, plain * 1.5, 0.01)
	assert_almost_eq(_of(events, Type.DAMAGE)[1].amount as float, ghost, 0.01, "o espírito não muda")


func test_possession_ends_and_does_not_stack() -> void:
	var battle := _battle("daniel", 1, 0.0)
	battle.hero.magic = 52
	_use(battle, "invocar")
	_use(battle, "invocar")
	_use(battle, "incorporar")
	_use(battle, "incorporar")
	assert_eq(battle.hero.drinks.size(), 1)
	assert_almost_eq(battle.hero.hit_multiplier(), 1.5, 0.001)
	_end_turn(battle)
	_end_turn(battle)
	assert_eq(_keys(_end_turn(battle), Type.DRINK_ENDED), [&"incorporado"])
	assert_almost_eq(battle.hero.hit_multiplier(), 1.0, 0.001)


func test_guarantor_turns_half_of_the_blow_into_debt() -> void:
	var plain := _battle("gustavo")
	_use(plain, "flechada")
	var full: float = _of(_use(plain, "flechada"), Type.DAMAGE)[-1].amount
	var battle := _battle("gustavo")
	_use(battle, "fiador")
	# A flecha certa paga 12 antes do golpe.
	battle.hero.gauge = 12
	var hurt: float = _of(_use(battle, "flechada"), Type.DAMAGE)[-1].amount
	assert_almost_eq(hurt, full / 2.0, 0.01)
	assert_eq(battle.hero.gauge, roundi(100.0 * (full / 2.0) / battle.hero.max_life))


func test_guarantor_charges_once_the_debt_is_full() -> void:
	var battle := _battle("gustavo", 1, 60.0)
	_use(battle, "fiador")
	battle.hero.gauge = 99
	var events := _use(battle, "flechada")
	assert_eq(_of(events, Type.LIFE_CHARGED).size(), 1)
	assert_eq(battle.hero.gauge, battle.hero.data.gauge.value_after_charge)


func test_defending_leaves_the_debt_of_the_guarantor_alone() -> void:
	var battle := _battle("gustavo")
	_use(battle, "fiador")
	battle.act(BattleAction.defend())
	assert_lt(battle.hero.life, battle.hero.max_life)
	assert_eq(battle.hero.gauge, 0)


func test_frozen_price_raises_every_blow_for_two_turns() -> void:
	var battle := _battle("serginho")
	var plain: float = _of(_use(battle, "estiletada"), Type.DAMAGE)[0].amount
	_end_turn(battle)
	_use(battle, "preco_congelado")
	assert_almost_eq(_of(_use(battle, "estiletada"), Type.DAMAGE)[0].amount as float, plain * 1.5, 0.01)
	for i: int in 2:
		assert_almost_eq(_of(_use(battle, "estiletada"), Type.DAMAGE)[0].amount as float, plain * 1.5, 0.01, "não sai com o golpe")
	assert_almost_eq(_of(_use(battle, "estiletada"), Type.DAMAGE)[0].amount as float, plain, 0.01, "acabou")


func test_open_wound_keeps_the_marks_for_three_turns() -> void:
	var battle := _battle("rael")
	battle.enemies[0].marks = 3
	_use(battle, "ferida_aberta")
	for i: int in 3:
		_end_turn(battle)
		assert_eq(battle.enemies[0].marks, 3)
	_end_turn(battle)
	assert_eq(battle.enemies[0].marks, 2)


func test_late_fees_add_a_year_and_hurt_until_the_limit() -> void:
	var battle := _battle("mauricio")
	battle.enemies[0].marks = 8
	_use(battle, "juros_de_mora")
	assert_eq(_keys(_end_turn(battle), Type.CURSE_HURT), [&"juros_de_mora"])
	assert_eq(battle.enemies[0].marks, 9)
	assert_eq(_of(_end_turn(battle), Type.CURSE_HURT).size(), 1)
	assert_eq(_of(_end_turn(battle), Type.CURSE_HURT).size(), 0, "no máximo, não nasce ano novo")
	assert_has(_keys(_end_turn(battle), Type.CURSE_ENDED), &"juros_de_mora")


func test_cleaning_turns_what_he_drank_into_ink() -> void:
	var battle := _battle("anderson", 1, 0.0)
	assert_false(_can_use(battle, "limpar_cabecote"), "não bebeu nada")
	_use(battle, "beber_vermelha")
	_use(battle, "beber_vermelha")
	battle.hero.inks.assign([0, 0, 1])
	battle.hero.magic = 24
	var actions: int = battle.actions_left
	var events := _use(battle, "limpar_cabecote")
	assert_eq(battle.actions_left, actions)
	assert_eq(battle.hero.inks, [2, 2, 2] as Array[int])
	assert_true(battle.hero.drinks.is_empty())
	assert_eq(_of(events, Type.DRINK_ENDED).size(), 2)


func test_superset_plays_the_chosen_card_and_the_next_of_the_deck() -> void:
	var battle := _battle("pedro")
	var hand: CardHand = battle.hero.hand
	var chosen: CardData = hand.at(1)
	var next: CardData = hand.next()
	var events := _use(battle, "superset", 0, 1)
	assert_eq(_keys(events, Type.CARD_PLAYED), [chosen.id, next.id])
	assert_eq(hand.last_played, next)
	assert_eq(hand.cards.size(), 3)
	assert_eq(battle.actions_left, 1, "uma ação só")


func test_superset_counts_both_for_the_combination() -> void:
	var battle := _battle("pedro")
	var hand: CardHand = battle.hero.hand
	var red: CardData = battle.hero.data.deck.cards[0]
	hand.record(red)
	hand.cards[0] = red
	hand.mark(red)
	var played: Array = _of(_use(battle, "superset", 0, 0), Type.CARD_PLAYED)
	assert_eq(played[-1].amount, float(CardHand.Combo.ALL_SAME))


func test_mirror_does_not_return_what_burns_later() -> void:
	var battle := _battle("binga")
	_use(battle, "bituca_acesa")
	assert_eq(battle.hero.last_skill_damage, 0.0)
	_end_turn(battle)
	_end_turn(battle)
	assert_eq(battle.hero.last_skill_damage, 0.0)
