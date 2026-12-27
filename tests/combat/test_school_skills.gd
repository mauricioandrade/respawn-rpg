extends GutTest
## A habilidade que cada herói aprende na rota da região 2.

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


func test_surprise_exam_hits_all_and_breaks_twice_the_concentration() -> void:
	var battle := _battle("dodo", [_move(20.0, 0.5)], 2)
	battle.hero.gauge = 2
	var events := _use(battle, "prova_surpresa")
	var hits: Array = _of(events, Type.DAMAGE)
	assert_eq(hits.size(), 2)
	assert_almost_eq(battle.enemies[0].concentration, 1000.0 - 2.0 * hits[0].amount, 0.01)
	assert_eq(battle.hero.gauge, 0)


func test_denied_appeal_stops_healing_rally_and_shell() -> void:
	var cure := _move(0.0)
	cure.heal_ratio = 0.5
	cure.rally_turns = 2
	cure.rally_multiplier = 1.5
	var battle := _battle("mauricio", [cure])
	var enemy: BattleEnemy = battle.enemies[0]
	enemy.broken_turns_left = 1
	_use(battle, "recurso_negado")
	assert_eq(enemy.marks, 2)
	var life: float = enemy.life
	for turn: int in 2:
		_defend(battle)
		if turn == 1:
			break
		_defend(battle)
	assert_almost_eq(enemy.life, life, 0.01, "não curou")
	assert_eq(enemy.rally_turns_left, 0)
	assert_eq(enemy.broken_turns_left, 1, "a couraça não voltou")
	var events: Array[BattleEvent] = []
	for action: int in 6:
		events += _defend(battle)
	assert_gt(_of(events, Type.RECOVERY_DENIED).size(), 0)
	assert_gt(_of(events, Type.ENEMY_HEALED).size(), 0, "passados os três turnos, volta a curar")


func test_support_spirit_heals_instead_of_attacking() -> void:
	var battle := _battle("daniel", [_move(0.0)])
	battle.hero.life = 20.0
	_use(battle, "suporte")
	var events := _defend(battle)
	assert_eq(_of(events, Type.SUMMON_ATTACK).size(), 0)
	assert_eq(_of(events, Type.SUMMON_HEAL).size(), 1)
	assert_almost_eq(battle.hero.life, 20.0 + battle.hero.max_life * 0.04, 0.01)
	assert_eq(battle.enemies[0].life, 2000.0)


func test_heat_barrier_weakens_and_burns_for_two_turns() -> void:
	var plain := _battle("binga", [_move(20.0)])
	plain.hero.magic = 0
	var full: float = _of(_attack_twice(plain), Type.DAMAGE)[-1].amount
	var battle := _battle("binga", [_move(20.0)])
	_use(battle, "barreira_de_calor")
	var first := _attack(battle)
	assert_almost_eq(_of(first, Type.DAMAGE)[-1].amount, full * 0.6, 0.01)
	assert_eq(_of(first, Type.PUNISHED).size(), 1)
	assert_eq(_of(first, Type.PUNISHED)[0].key, &"barreira")
	var second := _attack_twice(battle)
	assert_eq(_of(second, Type.PUNISHED).size(), 1)
	assert_eq(_of(second, Type.BARRIER_ENDED).size(), 1)
	assert_eq(_of(_attack_twice(battle), Type.PUNISHED).size(), 0)


func test_the_barrier_can_win_the_battle() -> void:
	var battle := _battle("binga", [_move(20.0)], 1, 3.0)
	_use(battle, "barreira_de_calor")
	var events := _defend(battle)
	assert_eq(battle.outcome, Battle.Outcome.VICTORY)
	assert_eq(_of(events, Type.FINISHED).size(), 1)


func test_paper_jam_weakens_the_blow_and_returns_the_rest() -> void:
	var plain := _battle("anderson", [_move(20.0)])
	var full: float = _of(_attack_twice(plain), Type.DAMAGE)[-1].amount
	var battle := _battle("anderson", [_move(20.0)])
	_use(battle, "atolamento")
	assert_eq(battle.hero.inks, [1, 1, 1] as Array[int])
	var events := _attack(battle)
	assert_almost_eq(_of(events, Type.DAMAGE)[-1].amount, full * 0.6, 0.01)
	assert_almost_eq(_of(events, Type.PUNISHED)[0].amount, full * 0.4, 0.1)
	assert_false(battle.enemies[0].has_curse(&"atolado"), "vale para um golpe só")


func test_broken_heart_grows_with_his_own_wounds() -> void:
	var healthy := _battle("rael", [_move(0.0)])
	var strong: float = _of(_use(healthy, "coracao_partido"), Type.DAMAGE)[0].amount
	var hurt := _battle("rael", [_move(0.0)])
	hurt.hero.life = hurt.hero.max_life * 0.25
	assert_gt(_of(_use(hurt, "coracao_partido"), Type.DAMAGE)[0].amount, strong * 2.0)


func test_marked_card_is_the_next_one_and_costs_no_action() -> void:
	var battle := _battle("pedro", [_move(0.0)])
	var hand: CardHand = battle.hero.hand
	var actions: int = battle.actions_left
	var marked_times: int = 0
	for color: String in ["vermelha", "amarela", "azul"]:
		var card: CardData = load("res://data/cards/%s.tres" % color)
		if hand.next() == card:
			assert_false(_can_use(battle, "marcar_" + color), "já é a próxima")
			continue
		_use(battle, "marcar_" + color)
		marked_times += 1
		assert_eq(hand.next(), card)
	assert_eq(battle.actions_left, actions)
	assert_eq(battle.hero.magic, battle.hero.data.magic - 3 * marked_times)
	var marked: CardData = hand.next()
	battle.act(BattleAction.use_skill(battle.hero.data.basic_attack, 0, 0))
	assert_eq(hand.cards.back(), marked)


func test_marking_never_creates_or_loses_cards() -> void:
	var deck: DeckData = (load("res://data/heroes/pedro.tres") as HeroData).battle.deck
	var rng := RandomNumberGenerator.new()
	rng.seed = 9
	var hand := CardHand.new(deck, rng)
	for i: int in 200:
		var card: CardData = deck.cards[i % deck.cards.size()]
		if hand.can_mark(card):
			hand.mark(card)
		hand.take(i % hand.cards.size())
	# Três voltas completas do baralho têm de trazer as mesmas quantidades.
	var all: Array[CardData] = hand.cards + hand._pile + hand._discard
	assert_eq(all.size(), deck.cards.size() * deck.copies)
	for card: CardData in deck.cards:
		assert_eq(all.count(card), deck.copies)


func test_expired_cancels_blows_but_not_spells() -> void:
	var battle := _battle("serginho", [_move(20.0)])
	battle.hero.gauge = 3
	_use(battle, "vencido")
	var events := _attack(battle)
	assert_eq(_of(events, Type.TURN_SKIPPED).size(), 1)
	assert_eq(battle.hero.life, battle.hero.max_life)
	battle.hero.gauge = 3
	assert_false(_can_use(battle, "vencido"), "não pega duas vezes seguidas")
	var caster := _battle("serginho", [_move(20.0, 0.5)])
	caster.hero.gauge = 3
	assert_false(_can_use(caster, "vencido"), "não pega em magia")


func test_pix_throws_the_whole_debt() -> void:
	var clean := _battle("gustavo", [_move(0.0)])
	var small: float = _of(_use(clean, "passa_o_pix"), Type.DAMAGE)[0].amount
	var battle := _battle("gustavo", [_move(0.0)])
	battle.hero.gauge = 80
	assert_gt(_of(_use(battle, "passa_o_pix"), Type.DAMAGE)[0].amount, small * 3.0)
	assert_eq(battle.hero.gauge, 0)


func _attack(battle: Battle) -> Array[BattleEvent]:
	return battle.act(BattleAction.use_skill(battle.hero.data.basic_attack, 0))


func _attack_twice(battle: Battle) -> Array[BattleEvent]:
	return _attack(battle) + _attack(battle)
