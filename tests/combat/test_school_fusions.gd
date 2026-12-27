extends GutTest
## A segunda fusão de cada herói, criada com a habilidade que ele aprende na rota da região 2.

const Type := BattleEvent.Type


func _move(power: float, concentration: float = 0.0) -> EnemyMoveData:
	var move := EnemyMoveData.new()
	move.id = &"golpe"
	move.power = power
	move.concentration = concentration
	return move


func _battle(hero_id: String, moves: Array[EnemyMoveData], count: int = 1, life: float = 2000.0) -> Battle:
	var config: CombatConfig = (load("res://data/combat_config.tres") as CombatConfig).duplicate()
	config.min_variation = 1.0
	config.max_variation = 1.0
	var data: HeroBattleData = (load("res://data/heroes/%s.tres" % hero_id) as HeroData).battle.duplicate()
	data.skills = data.skills + data.later_skills
	data.skills.append(data.fusions[1].result)
	var enemies: Array[EnemyData] = []
	for i: int in count:
		var enemy := EnemyData.new()
		enemy.life = life
		enemy.attack = 20.0
		enemy.defense = 10.0
		enemy.moves = moves
		enemies.append(enemy)
	var rng := RandomNumberGenerator.new()
	rng.seed = 4
	var battle := Battle.new(data, {}, enemies, load("res://data/modes/aventura.tres"), config, rng)
	battle.start()
	return battle


func _use(battle: Battle, id: String, target: int = 0) -> Array[BattleEvent]:
	var action := BattleAction.use_skill(load("res://data/skills/%s.tres" % id), target)
	assert_true(battle.is_valid(action), id)
	return battle.act(action)


func _can_use(battle: Battle, id: String) -> bool:
	return battle.is_valid(BattleAction.use_skill(load("res://data/skills/%s.tres" % id), 0))


func _defend(battle: Battle) -> Array[BattleEvent]:
	return battle.act(BattleAction.defend())


func _of(events: Array[BattleEvent], type: Type) -> Array:
	return events.filter(func(event: BattleEvent) -> bool: return event.type == type)


func test_class_council_hits_all_and_hurts_the_wounded_more() -> void:
	var battle := _battle("dodo", [_move(0.0)], 2)
	battle.hero.gauge = 4
	battle.enemies[1].life = 400.0
	var hits: Array = _of(_use(battle, "conselho_de_classe"), Type.DAMAGE)
	assert_eq(hits.size(), 2)
	assert_gt(hits[1].amount, hits[0].amount * 1.5)


func test_free_shower_soaks_who_hits_the_barrier() -> void:
	var battle := _battle("binga", [_move(20.0)])
	_use(battle, "ducha_gratis")
	assert_false(&"encharcado" in battle.enemies[0].statuses)
	var events := _defend(battle)
	assert_eq(_of(events, Type.PUNISHED).size(), 1)
	assert_eq(_of(events, Type.STATUS_ADDED).size(), 1)
	assert_true(&"encharcado" in battle.enemies[0].statuses)


func test_who_dies_on_the_barrier_is_not_soaked() -> void:
	var battle := _battle("binga", [_move(20.0)], 1, 3.0)
	_use(battle, "ducha_gratis")
	assert_eq(_of(_defend(battle), Type.STATUS_ADDED).size(), 0)
	assert_eq(battle.outcome, Battle.Outcome.VICTORY)


func test_carry_spends_the_whole_tilt() -> void:
	var calm := _battle("daniel", [_move(0.0)])
	var small: float = _of(_use(calm, "carry"), Type.DAMAGE)[0].amount
	var battle := _battle("daniel", [_move(0.0)])
	battle.hero.gauge = 80
	assert_gt(_of(_use(battle, "carry"), Type.DAMAGE)[0].amount, small * 5.0)
	assert_eq(battle.hero.gauge, 0)


func test_clean_name_clears_the_debt_and_steadies_two_arrows() -> void:
	var battle := _battle("gustavo", [_move(0.0)])
	battle.hero.gauge = 80
	_use(battle, "nome_limpo")
	assert_eq(battle.hero.gauge, 0)
	for arrow: int in 2:
		assert_ne(battle.hero.aim(), BattleHero.Aim.CROOKED)
		_attack(battle)
	assert_eq(battle.hero.steady_shots, 0)


func test_take_three_cuts_three_times_and_weakens_one_blow() -> void:
	var plain := _battle("serginho", [_move(20.0)])
	var full: float = _of(_attack_twice(plain), Type.DAMAGE)[-1].amount
	var battle := _battle("serginho", [_move(20.0)])
	battle.hero.gauge = 2
	assert_eq(_of(_use(battle, "leve_3_pague_2"), Type.DAMAGE).size(), 3)
	assert_almost_eq(_of(_attack(battle), Type.DAMAGE)[-1].amount, full * 0.8, 0.01)
	assert_almost_eq(_of(_attack_twice(battle), Type.DAMAGE)[-1].amount, full, 0.01)


func test_heartache_gives_back_part_of_the_damage() -> void:
	var battle := _battle("rael", [_move(0.0)])
	battle.hero.life = battle.hero.max_life * 0.25
	var before: float = battle.hero.life
	var events := _use(battle, "sofrencia")
	var dealt: float = _of(events, Type.DAMAGE)[0].amount
	assert_almost_eq(battle.hero.life, before + dealt * 0.25, 0.01)
	assert_eq(_of(events, Type.HEAL).size(), 1)


func test_heartache_never_heals_past_full_life() -> void:
	var battle := _battle("rael", [_move(0.0)])
	assert_eq(_of(_use(battle, "sofrencia"), Type.HEAL).size(), 0)
	battle = _battle("rael", [_move(0.0)])
	battle.hero.life = battle.hero.max_life - 0.5
	_use(battle, "sofrencia")
	assert_eq(battle.hero.life, battle.hero.max_life)


func test_maximum_sentence_needs_ten_years() -> void:
	var battle := _battle("mauricio", [_move(0.0)])
	battle.enemies[0].marks = 9
	assert_false(_can_use(battle, "pena_maxima"))
	battle.enemies[0].marks = 10
	_use(battle, "pena_maxima")
	assert_eq(battle.enemies[0].marks, 0)
	assert_true(battle.enemies[0].is_alive(), "vida cheia não é executada")


func test_maximum_sentence_executes_the_wounded_but_not_a_boss() -> void:
	var battle := _battle("mauricio", [_move(0.0)])
	battle.enemies[0].marks = 10
	battle.enemies[0].life = 1000.0
	var events := _use(battle, "pena_maxima")
	assert_eq(_of(events, Type.EXECUTED).size(), 1)
	assert_eq(_of(events, Type.FINISHED).size(), 1)
	assert_eq(battle.outcome, Battle.Outcome.VICTORY)
	var against_boss := _battle("mauricio", [_move(0.0)])
	against_boss.enemies[0].data.is_boss = true
	against_boss.enemies[0].marks = 10
	against_boss.enemies[0].life = 1000.0
	assert_eq(_of(_use(against_boss, "pena_maxima"), Type.EXECUTED).size(), 0)
	assert_true(against_boss.enemies[0].is_alive())


func test_both_sides_returns_double_what_got_through() -> void:
	var battle := _battle("anderson", [_move(20.0)])
	_use(battle, "frente_e_verso")
	assert_eq(battle.hero.inks, [0, 0, 0] as Array[int])
	var events := _attack(battle)
	var taken: float = _of(events, Type.DAMAGE)[-1].amount
	assert_almost_eq(_of(events, Type.PUNISHED)[0].amount, taken * 2.0, 0.01)


func test_both_paper_jams_do_not_add_up() -> void:
	var plain := _battle("anderson", [_move(20.0)])
	var full: float = _of(_attack_twice(plain), Type.DAMAGE)[-1].amount
	var battle := _battle("anderson", [_move(20.0)])
	_use(battle, "atolamento")
	battle.hero.inks.fill(2)
	var events := _use(battle, "frente_e_verso")
	assert_almost_eq(_of(events, Type.DAMAGE)[-1].amount, full * 0.5, 0.01, "vale a última")
	assert_eq(_of(events, Type.PUNISHED).size(), 1)


func test_rigged_deck_fills_the_hand_for_free() -> void:
	var battle := _battle("pedro", [_move(0.0)])
	var actions: int = battle.actions_left
	_use(battle, "viciar_vermelha")
	var red: CardData = load("res://data/cards/vermelha.tres")
	assert_eq(battle.hero.hand.cards, [red, red, red] as Array[CardData])
	assert_eq(battle.actions_left, actions)
	assert_false(_can_use(battle, "viciar_vermelha"), "não sobrou vermelha fora da mão")


func test_gathering_never_creates_or_loses_cards() -> void:
	var deck: DeckData = (load("res://data/heroes/pedro.tres") as HeroData).battle.deck
	var rng := RandomNumberGenerator.new()
	rng.seed = 9
	var hand := CardHand.new(deck, rng)
	hand.keep(0)
	for i: int in 200:
		var card: CardData = deck.cards[i % deck.cards.size()]
		if hand.can_gather(card):
			hand.gather(card)
			assert_eq(hand.cards.size(), deck.hand_size)
		assert_not_null(hand.next())
		hand.take(i % hand.cards.size())
	var all: Array[CardData] = hand.cards + hand._pile + hand._discard
	all.append(hand.sleeve)
	for card: CardData in deck.cards:
		assert_eq(all.count(card), deck.copies)


func _attack(battle: Battle) -> Array[BattleEvent]:
	return battle.act(BattleAction.use_skill(battle.hero.data.basic_attack, 0))


func _attack_twice(battle: Battle) -> Array[BattleEvent]:
	return _attack(battle) + _attack(battle)
