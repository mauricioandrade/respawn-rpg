extends GutTest
## O Rei Demônio: três etapas, a conta que cresce, e a contraproposta que mexe no que é de cada herói.

const Type := BattleEvent.Type
const HEROES: Array[StringName] = [&"dodo", &"binga", &"daniel", &"gustavo", &"serginho", &"rael", &"mauricio", &"anderson", &"pedro"]
const BLOW_LIMIT: float = 0.6
const WARNED_FROM: float = 0.35

var _potion: ItemData = load("res://data/items/pocao.tres")


func _king(hero_id: StringName) -> EnemyData:
	return load("res://data/enemies/rei_%s.tres" % hero_id)


func _battle(hero_id: StringName, enemy: EnemyData) -> Battle:
	var hero: HeroBattleData = (load("res://data/heroes/%s.tres" % hero_id) as HeroData).battle.duplicate()
	hero.life = 5000.0
	var battle := Battle.new(
		hero, {_potion: 3}, [enemy] as Array[EnemyData], load("res://data/modes/aventura.tres"),
		load("res://data/combat_config.tres"), RandomNumberGenerator.new()
	)
	battle.purse = 100
	battle.start()
	return battle


## Um inimigo que só repete a contraproposta feita a este herói.
func _offer_battle(hero_id: StringName) -> Battle:
	var enemy := EnemyData.new()
	enemy.life = 9000.0
	enemy.attack = 50.0
	enemy.defense = 20.0
	enemy.moves = [_offer(hero_id)] as Array[EnemyMoveData]
	return _battle(hero_id, enemy)


func _offer(hero_id: StringName) -> EnemyMoveData:
	var last: EnemyPhaseData = _king(hero_id).phases[-1]
	return last.moves[last.moves.find_custom(func(move: EnemyMoveData) -> bool: return move.taunt != "")]


## Gasta as ações do turno e volta com o que aconteceu.
func _pass_turn(battle: Battle, action: BattleAction) -> Array[BattleEvent]:
	var events: Array[BattleEvent] = []
	var turn: int = battle.turn
	while battle.turn == turn:
		var next: BattleAction = action if battle.is_valid(action) else BattleAction.use_skill(battle.hero.data.basic_attack)
		events.append_array(battle.act(next))
	return events


func _attack(battle: Battle) -> BattleAction:
	return BattleAction.use_skill(battle.hero.data.basic_attack)


func test_every_hero_meets_the_same_king_with_a_personal_offer() -> void:
	var offers: Dictionary[StringName, bool] = {}
	for id: StringName in HEROES:
		var king: EnemyData = _king(id)
		assert_eq(king.id, &"rei_demonio")
		assert_eq(king.phases.map(func(phase: EnemyPhaseData) -> float: return phase.life_ratio), [1.0, 0.65, 0.3])
		assert_eq(king.phases.map(func(phase: EnemyPhaseData) -> int: return phase.ban), [
			EnemyPhaseData.Ban.NONE, EnemyPhaseData.Ban.ITEM, EnemyPhaseData.Ban.NONE,
		])
		assert_not_null(king.phases[1].sheet)
		assert_not_null(king.phases[2].sheet)
		offers[_offer(id).id] = true
	assert_eq(offers.size(), HEROES.size(), "cada um ouve uma proposta diferente")


func test_strong_blows_are_announced_and_never_pass_the_limit() -> void:
	for id: StringName in HEROES:
		for phase: EnemyPhaseData in _king(id).phases:
			for move: EnemyMoveData in phase.moves:
				# Seis usos do Banco de Horas é uma etapa muito mais longa que a meta.
				var blow: float = (move.life_ratio + move.life_ratio_per_use * 5.0) * move.dry_multiplier
				assert_lte(blow, BLOW_LIMIT, move.display_name)
				if move.life_ratio >= WARNED_FROM or move.taunt != "":
					assert_true(move.is_heavy, move.display_name)


func test_items_are_banned_only_in_overtime() -> void:
	var battle: Battle = _battle(&"dodo", _king(&"dodo"))
	battle.hero.life = 1000.0
	assert_true(battle.is_valid(BattleAction.use_item(_potion)))
	battle.enemies[0].life = battle.enemies[0].max_life * 0.6
	_pass_turn(battle, BattleAction.defend())
	assert_false(battle.is_valid(BattleAction.use_item(_potion)))
	battle.enemies[0].life = battle.enemies[0].max_life * 0.25
	_pass_turn(battle, BattleAction.defend())
	assert_true(battle.is_valid(BattleAction.use_item(_potion)))


func test_repeated_blow_takes_a_bigger_share_each_time() -> void:
	var enemy := EnemyData.new()
	enemy.life = 9000.0
	enemy.attack = 50.0
	enemy.defense = 20.0
	enemy.moves = [load("res://data/enemies/rei/banco_de_horas.tres")] as Array[EnemyMoveData]
	var battle: Battle = _battle(&"dodo", enemy)
	var lost: Array[float] = []
	for i: int in 3:
		var before: float = battle.hero.life
		_pass_turn(battle, _attack(battle))
		lost.append((before - battle.hero.life) / battle.hero.max_life)
	assert_almost_eq(lost[0], 0.12, 0.002)
	assert_almost_eq(lost[1], 0.16, 0.002)
	assert_almost_eq(lost[2], 0.20, 0.002)


func test_dry_hero_loses_more_life() -> void:
	var battle: Battle = _offer_battle(&"binga")
	battle.hero.magic = 40
	_pass_turn(battle, _attack(battle))
	assert_almost_eq(battle.hero.life / battle.hero.max_life, 0.85, 0.002)
	battle.hero.magic = 0
	var before: float = battle.hero.life
	_pass_turn(battle, _attack(battle))
	assert_almost_eq((before - battle.hero.life) / battle.hero.max_life, 0.21, 0.002)


func test_offer_moves_the_gauge() -> void:
	var cases: Dictionary[StringName, Array] = {&"dodo": [3, 0], &"serginho": [3, 0], &"daniel": [10, 50], &"gustavo": [10, 40]}
	for id: StringName in cases:
		var battle: Battle = _offer_battle(id)
		battle.hero.gauge = cases[id][0]
		battle._spoil(0, _offer(id))
		assert_eq(battle.hero.gauge, cases[id][1], id)


func test_offer_closes_marks() -> void:
	var rael: Battle = _offer_battle(&"rael")
	rael.enemies[0].marks = 5
	rael._spoil(0, _offer(&"rael"))
	assert_eq(rael.enemies[0].marks, 0)
	var mauricio: Battle = _offer_battle(&"mauricio")
	mauricio.enemies[0].marks = 7
	mauricio._spoil(0, _offer(&"mauricio"))
	assert_eq(mauricio.enemies[0].marks, 3)


func test_offer_empties_the_fullest_ink() -> void:
	var battle: Battle = _offer_battle(&"anderson")
	var fullest: int = battle.hero.fullest_ink()
	battle._rob(0, _offer(&"anderson"))
	assert_eq(battle.hero.inks[fullest], 0)


func test_offer_discards_the_strongest_card() -> void:
	var battle: Battle = _offer_battle(&"pedro")
	var hand: CardHand = battle.hero.hand
	var strongest: CardData = hand.cards[0]
	for card: CardData in hand.cards:
		if card.skill.power > strongest.skill.power:
			strongest = card
	var before: int = hand.cards.count(strongest)
	var next: CardData = hand.next_card() if hand.has_method("next_card") else null
	battle._spoil(0, _offer(&"pedro"))
	assert_eq(hand.cards.size(), battle.hero.data.deck.hand_size)
	if next != strongest:
		assert_eq(hand.cards.count(strongest), before - 1)


func test_defending_refuses_every_offer() -> void:
	for id: StringName in HEROES:
		var battle: Battle = _offer_battle(id)
		battle.hero.gauge = 1
		battle.enemies[0].marks = 4
		var magic: int = battle.hero.magic
		var inks: Array = battle.hero.inks.duplicate()
		var cards: Array = battle.hero.hand.cards.duplicate() if battle.hero.hand != null else []
		battle.act(BattleAction.defend())
		assert_true(battle.hero.is_defending, id)
		var gauge: int = battle.hero.gauge
		battle._spoil(0, _offer(id))
		battle._rob(0, _offer(id))
		assert_eq(battle.hero.gauge, gauge, id)
		assert_eq(battle.enemies[0].marks, 4, id)
		assert_eq(battle.hero.magic, magic, id)
		assert_eq(battle.hero.inks, inks, id)
		if battle.hero.hand != null:
			assert_eq(battle.hero.hand.cards, cards, id)
