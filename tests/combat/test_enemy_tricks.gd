extends GutTest
## O que os inimigos da região 2 em diante fazem além de bater: magia, ajuda, veneno e etapas.

const Type := BattleEvent.Type

var _potion: ItemData = load("res://data/items/pocao.tres")


func _move(id: StringName, power: float) -> EnemyMoveData:
	var move := EnemyMoveData.new()
	move.id = id
	move.power = power
	return move


func _enemy(life: float, moves: Array[EnemyMoveData]) -> EnemyData:
	var enemy := EnemyData.new()
	enemy.life = life
	enemy.attack = 10.0
	enemy.defense = 10.0
	enemy.moves = moves
	return enemy


func _battle(enemies: Array[EnemyData], hero_id: String = "dodo") -> Battle:
	var config: CombatConfig = (load("res://data/combat_config.tres") as CombatConfig).duplicate()
	config.min_variation = 1.0
	config.max_variation = 1.0
	var hero: HeroData = load("res://data/heroes/%s.tres" % hero_id)
	var battle := Battle.new(
		hero.battle, {_potion: 3}, enemies, load("res://data/modes/aventura.tres"), config, RandomNumberGenerator.new()
	)
	battle.start()
	return battle


func _attack(battle: Battle, target: int = 0) -> Array[BattleEvent]:
	return battle.act(BattleAction.use_skill(battle.hero.data.basic_attack, target))


func _defend_turn(battle: Battle) -> Array[BattleEvent]:
	return battle.act(BattleAction.defend()) + battle.act(BattleAction.defend())


func _of(events: Array[BattleEvent], type: Type) -> Array:
	return events.filter(func(event: BattleEvent) -> bool: return event.type == type)


func _spell(id: StringName, power: float, concentration: float) -> EnemyMoveData:
	var spell := _move(id, power)
	spell.concentration = concentration
	return spell


func test_enough_damage_breaks_the_spell() -> void:
	var battle := _battle([_enemy(1000.0, [_spell(&"magia", 30.0, 0.001), _move(&"golpe", 10.0)])])
	var before: float = battle.hero.life
	var events := _attack(battle)
	assert_eq(_of(events, Type.SPELL_BROKEN).size(), 1)
	assert_eq(_of(events, Type.CONCENTRATION_CHANGED)[0].amount, 0.0)
	events = _attack(battle)
	assert_eq(_of(events, Type.SPELL_BROKEN).size(), 0, "só falha uma vez")
	assert_eq(battle.hero.life, before, "perdeu a vez")
	assert_eq(battle.enemies[0].intent().id, &"golpe", "e perdeu a magia")


func test_little_damage_only_shakes_the_concentration() -> void:
	var battle := _battle([_enemy(1000.0, [_spell(&"magia", 30.0, 0.9)])])
	var before: float = battle.hero.life
	var shaken: float = _of(_attack(battle), Type.CONCENTRATION_CHANGED)[0].amount
	assert_between(shaken, 0.01, 0.99)
	_attack(battle)
	assert_lt(battle.hero.life, before, "a magia saiu")
	assert_almost_eq(battle.enemies[0].concentration, 900.0, 0.01, "a próxima começa inteira")


func test_common_hits_have_no_concentration() -> void:
	var battle := _battle([_enemy(1000.0, [_move(&"golpe", 10.0)])])
	assert_eq(_of(_attack(battle), Type.CONCENTRATION_CHANGED).size(), 0)


func test_spells_in_a_row_are_not_broken_twice_in_a_row() -> void:
	var battle := _battle([_enemy(1000.0, [_spell(&"magia", 30.0, 0.001)])])
	_attack(battle)
	_attack(battle)
	var before: float = battle.hero.life
	_attack(battle)
	_attack(battle)
	assert_lt(battle.hero.life, before)


func test_healer_helps_everyone_standing_and_does_not_hit() -> void:
	var heal := _spell(&"curativo", 0.0, 0.9)
	heal.heal_ratio = 0.1
	var battle := _battle([_enemy(1000.0, [_move(&"golpe", 10.0)]), _enemy(500.0, [heal])])
	battle.enemies[0].life = 500.0
	battle.enemies[1].life = 480.0
	var events := _defend_turn(battle)
	assert_almost_eq(battle.enemies[0].life, 600.0, 0.01)
	assert_almost_eq(battle.enemies[1].life, 500.0, 0.01, "não passa da vida máxima")
	assert_eq(_of(events, Type.ENEMY_HEALED).size(), 2)
	assert_eq(_of(events, Type.DAMAGE).size(), 1, "só o outro bateu")


func test_rally_makes_everyone_hit_harder_for_a_while() -> void:
	var bell := _move(&"sino", 0.0)
	bell.rally_multiplier = 2.0
	bell.rally_turns = 2
	var quiet := _move(&"nada", 0.0)
	var battle := _battle([_enemy(1000.0, [_move(&"golpe", 20.0)]), _enemy(1000.0, [bell, quiet, quiet])])
	var hits: Array[float] = []
	for i: int in 3:
		hits.append(_of(_defend_turn(battle), Type.DAMAGE)[0].amount)
	assert_almost_eq(hits[1], hits[0] * 2.0, 0.01, "quem tocou depois reforça o turno seguinte")
	assert_almost_eq(hits[2], hits[0], 0.01, "depois acaba")


func test_repeated_hit_grows() -> void:
	var move := _move(&"licao", 10.0)
	move.power_per_use = 10.0
	var battle := _battle([_enemy(1000.0, [move])])
	var first: float = _of(_defend_turn(battle), Type.DAMAGE)[0].amount
	var second: float = _of(_defend_turn(battle), Type.DAMAGE)[0].amount
	assert_almost_eq(second, first * 2.0, 0.01)


func test_drain_gives_life_back() -> void:
	var bite := _move(&"mordida", 40.0)
	bite.drain = 0.5
	var battle := _battle([_enemy(1000.0, [bite])])
	battle.enemies[0].life = 500.0
	var events := _defend_turn(battle)
	assert_almost_eq(battle.enemies[0].life, 500.0 + _of(events, Type.DAMAGE)[0].amount * 0.5, 0.01)


func _poisoner() -> EnemyData:
	var spit := _move(&"cuspe", 10.0)
	spit.ailment = AilmentData.new()
	spit.ailment.status = &"envenenado"
	spit.ailment.turns = 2
	spit.ailment.life_ratio_per_turn = 0.1
	return _enemy(1000.0, [spit, _move(&"nada", 0.0), _move(&"nada", 0.0), _move(&"nada", 0.0)])


func test_poison_hurts_for_its_turns_and_never_kills() -> void:
	var battle := _battle([_poisoner()])
	_attack(battle)
	var events := _attack(battle)
	assert_eq(_of(events, Type.AILMENT_ADDED).size(), 1)
	assert_almost_eq(_of(events, Type.AILMENT_HURT)[0].amount, battle.hero.max_life * 0.1, 0.01)
	battle.hero.life = 2.0
	events = _defend_turn(battle)
	assert_eq(battle.hero.life, 1.0)
	assert_eq(_of(events, Type.AILMENT_ENDED).size(), 1)
	assert_eq(battle.outcome, Battle.Outcome.ONGOING)


func test_defending_avoids_the_poison() -> void:
	var battle := _battle([_poisoner()])
	assert_eq(_of(_defend_turn(battle), Type.AILMENT_ADDED).size(), 0)


func _principal() -> EnemyData:
	var boss := _enemy(1000.0, [])
	boss.is_boss = true
	for row: Array in [
		[1.0, EnemyPhaseData.Ban.ITEM, &"um"], [0.6, EnemyPhaseData.Ban.SKILLS, &"dois"],
		[0.3, EnemyPhaseData.Ban.DEFEND, &"tres"]
	]:
		var phase := EnemyPhaseData.new()
		phase.life_ratio = row[0]
		phase.ban = row[1]
		phase.moves = [_move(row[2], 5.0)]
		boss.phases.append(phase)
	return boss


func _kinds(battle: Battle) -> Array:
	return battle.valid_actions().map(func(action: BattleAction) -> int: return action.kind)


func test_each_phase_bans_something_else_and_changes_the_moves() -> void:
	var battle := _battle([_principal()])
	assert_false(BattleAction.Kind.ITEM in _kinds(battle))
	assert_true(BattleAction.Kind.DEFEND in _kinds(battle))
	battle.enemies[0].life = 590.0
	assert_eq(battle.enemies[0].ban(), EnemyPhaseData.Ban.ITEM, "nada muda no meio do turno")
	var events := _defend_turn(battle)
	assert_eq(_of(events, Type.PHASE_STARTED)[0].amount, 1.0)
	assert_eq(battle.enemies[0].intent().id, &"dois")
	assert_true(BattleAction.Kind.ITEM in _kinds(battle))
	for action: BattleAction in battle.valid_actions():
		assert_true(action.skill == null or action.skill == battle.hero.data.basic_attack)
	battle.enemies[0].life = 200.0
	_defend_turn(battle)
	assert_false(BattleAction.Kind.DEFEND in _kinds(battle))
	assert_true(battle.valid_actions().any(func(action: BattleAction) -> bool: return action.skill != null))


func test_big_hit_can_skip_a_phase() -> void:
	var battle := _battle([_principal()])
	battle.enemies[0].life = 100.0
	assert_eq(_of(_defend_turn(battle), Type.PHASE_STARTED)[0].amount, 2.0)


func test_the_basic_attack_is_never_banned(hero_id: String = use_parameters(
	["dodo", "binga", "daniel", "gustavo", "serginho", "rael", "mauricio", "anderson", "pedro"]
)) -> void:
	var battle := _battle([_principal()], hero_id)
	for i: int in 3:
		battle.enemies[0].phase = i
		assert_true(battle.is_valid(BattleAction.use_skill(battle.hero.data.basic_attack)))
