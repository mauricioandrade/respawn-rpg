extends GutTest
## O chão da região 3: óleo que alguém derrama, fogo que queima os dois lados e quem mergulha.

const Type := BattleEvent.Type
const State := FloorData.State

var _potion: ItemData = load("res://data/items/pocao.tres")
var _data: FloorData = load("res://data/floor/oleo.tres")


func _move(id: StringName, power: float, effect: FloorData.Effect = FloorData.Effect.NONE) -> EnemyMoveData:
	var move := EnemyMoveData.new()
	move.id = id
	move.power = power
	move.floor_effect = effect
	return move


func _enemy(moves: Array[EnemyMoveData], life: float = 1000.0) -> EnemyData:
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


func _spiller() -> EnemyData:
	var moves: Array[EnemyMoveData] = [_move(&"derrama", 0.0, FloorData.Effect.SPILL)]
	for i: int in 9:
		moves.append(_move(&"nada", 0.0))
	return _enemy(moves)


## Mergulha no primeiro turno e ataca no segundo.
func _diver() -> EnemyData:
	var dive := _move(&"mergulho", 0.0, FloorData.Effect.SPILL)
	dive.dives = true
	var ambush := _move(&"emboscada", 20.0)
	ambush.burning_multiplier = 2.0
	return _enemy([dive, ambush, _move(&"nada", 0.0), _move(&"nada", 0.0)])


func _defend_turn(battle: Battle) -> Array[BattleEvent]:
	return battle.act(BattleAction.defend()) + battle.act(BattleAction.defend())


func _attack(battle: Battle, target: int = 0) -> BattleAction:
	return BattleAction.use_skill(battle.hero.data.basic_attack, target)


func _skill(battle: Battle, id: StringName) -> SkillData:
	for skill: SkillData in battle.hero.data.skills + battle.hero.data.later_skills:
		if skill.id == id:
			return skill
	return null


func _of(events: Array[BattleEvent], type: Type) -> Array:
	return events.filter(func(event: BattleEvent) -> bool: return event.type == type)


func test_lighting_needs_oil() -> void:
	var battle := _battle([_spiller()])
	assert_false(battle.is_valid(BattleAction.light()), "chão limpo não pega fogo")
	var events := _defend_turn(battle)
	assert_eq(_of(events, Type.FLOOR_CHANGED)[0].amount, float(State.OIL))
	assert_true(battle.is_valid(BattleAction.light()))
	battle.act(BattleAction.light())
	assert_eq(battle.actions_left, 1, "acender gasta uma ação")
	assert_false(battle.is_valid(BattleAction.light()), "já está pegando fogo")


func test_fire_burns_both_sides_for_its_turns() -> void:
	var battle := _battle([_spiller(), _enemy([_move(&"nada", 0.0)])])
	_defend_turn(battle)
	battle.act(BattleAction.light())
	var burned: int = 0
	var events := battle.act(_attack(battle))
	for turn: int in _data.burn_turns:
		assert_eq(_of(events, Type.BURNED).size(), 3, "os dois inimigos e o herói")
		burned += 1
		assert_eq(battle.ground.turns_left, _data.burn_turns - burned)
		events = battle.act(_attack(battle)) + battle.act(_attack(battle))
	assert_eq(_of(events, Type.BURNED).size(), 0)
	assert_eq(battle.ground.state, State.CLEAN, "queimou, acabou o óleo")
	assert_almost_eq(battle.hero.life, battle.hero.max_life * (1.0 - _data.hero_life_ratio * _data.burn_turns), 0.01)
	assert_almost_eq(battle.enemies[1].life, 1000.0 - _data.enemy_damage * _data.burn_turns, 0.01)


func test_defending_halves_the_burn_and_the_fire_never_kills_the_hero() -> void:
	var battle := _battle([_spiller()])
	_defend_turn(battle)
	battle.act(BattleAction.light())
	var events := battle.act(BattleAction.defend())
	assert_almost_eq(_of(events, Type.BURNED)[-1].amount, battle.hero.max_life * _data.hero_life_ratio * _data.defend_multiplier, 0.01)
	battle.hero.life = 2.0
	_defend_turn(battle)
	assert_eq(battle.hero.life, 1.0)
	assert_eq(battle.outcome, Battle.Outcome.ONGOING)


func test_fire_can_win_the_battle() -> void:
	var battle := _battle([_spiller()])
	_defend_turn(battle)
	battle.act(BattleAction.light())
	battle.enemies[0].life = 1.0
	battle.act(BattleAction.defend())
	assert_eq(battle.outcome, Battle.Outcome.VICTORY)


func test_oil_on_fire_changes_nothing() -> void:
	var ground := BattleFloor.new(3)
	assert_false(ground.apply(FloorData.Effect.LIGHT))
	assert_true(ground.apply(FloorData.Effect.SPILL))
	assert_false(ground.apply(FloorData.Effect.SPILL), "óleo em cima de óleo não muda nada")
	assert_true(ground.apply(FloorData.Effect.LIGHT))
	ground.age()
	assert_eq(ground.turns_left, 2)
	assert_false(ground.apply(FloorData.Effect.SPILL))
	assert_eq(ground.turns_left, 2)
	assert_true(ground.is_burning())


func test_fire_skill_lights_for_free_and_water_puts_it_out() -> void:
	var battle := _battle([_spiller()], "binga")
	_defend_turn(battle)
	battle.act(BattleAction.use_skill(_skill(battle, &"faisca")))
	assert_true(battle.ground.is_burning())
	var events := battle.act(BattleAction.use_skill(_skill(battle, &"jato")))
	assert_eq(battle.ground.state, State.CLEAN)
	assert_eq(_of(events, Type.BURNED).size(), 0)


func test_water_does_not_remove_the_oil() -> void:
	var battle := _battle([_spiller()], "binga")
	_defend_turn(battle)
	battle.act(BattleAction.use_skill(_skill(battle, &"jato")))
	assert_true(battle.ground.has_oil())


func test_fire_softens_the_shell_while_it_lasts() -> void:
	var beetle := _spiller()
	beetle.defense = 50.0
	beetle.broken_defense = 5.0
	beetle.broken_turns = 2
	beetle.shell_breaker = _data.shell_breaker
	var battle := _battle([beetle])
	_defend_turn(battle)
	assert_eq(battle.enemies[0].defense(), 50.0)
	assert_eq(_of(battle.act(BattleAction.light()), Type.SHELL_BROKEN).size(), 1, "amolece na hora")
	assert_eq(battle.enemies[0].defense(), 5.0)
	battle.act(BattleAction.defend())
	for turn: int in _data.burn_turns - 1:
		assert_eq(battle.enemies[0].defense(), 5.0)
		_defend_turn(battle)
	assert_eq(battle.ground.state, State.CLEAN)
	assert_eq(battle.enemies[0].defense(), 5.0, "ainda quente no turno seguinte")
	assert_eq(_of(_defend_turn(battle), Type.SHELL_RESTORED).size(), 1)
	assert_eq(battle.enemies[0].defense(), 50.0)


func test_some_heal_in_the_fire() -> void:
	var imp := _enemy([_move(&"nada", 0.0)])
	imp.fire_multiplier = 0.0
	imp.fire_heal_ratio = 0.1
	var battle := _battle([_spiller(), imp])
	battle.enemies[1].life = 500.0
	_defend_turn(battle)
	battle.act(BattleAction.light())
	battle.act(BattleAction.defend())
	assert_almost_eq(battle.enemies[1].life, 600.0, 0.01)


func test_enemy_can_light_the_oil() -> void:
	var lighter := _enemy([_move(&"nada", 0.0), _move(&"acende", 5.0, FloorData.Effect.LIGHT), _move(&"nada", 0.0)])
	var battle := _battle([_spiller(), lighter])
	_defend_turn(battle)
	_defend_turn(battle)
	assert_true(battle.ground.is_burning())
	assert_eq(battle.ground.turns_left, _data.burn_turns - 1, "queima já neste turno")


func test_submerged_enemy_is_out_of_reach_and_comes_back_to_strike() -> void:
	var battle := _battle([_diver()])
	assert_eq(_of(_defend_turn(battle), Type.SUBMERGED).size(), 1)
	assert_false(battle.can_reach(0))
	assert_false(battle.is_valid(_attack(battle)))
	assert_true(battle.is_valid(BattleAction.defend()))
	var events := _defend_turn(battle)
	assert_eq(_of(events, Type.SURFACED)[0].amount, 0.0)
	assert_eq(_of(events, Type.DAMAGE).size(), 1, "a emboscada saiu")
	assert_true(battle.is_valid(_attack(battle)))


func test_fire_brings_the_diver_up_stunned() -> void:
	var battle := _battle([_diver()])
	_defend_turn(battle)
	var events := battle.act(BattleAction.light())
	assert_eq(_of(events, Type.SURFACED)[0].amount, 1.0)
	assert_true(battle.enemies[0].has_curse(_data.stun.status))
	assert_almost_eq(battle.enemies[0].defense(), 10.0 * _data.stun.defense_multiplier, 0.01)
	assert_true(battle.is_valid(_attack(battle)), "já dá para bater com a outra ação")
	events = battle.act(_attack(battle))
	assert_eq(_of(events, Type.TURN_SKIPPED).size(), 1)
	assert_eq(_of(events, Type.DAMAGE).size(), 1, "só o golpe do herói")
	assert_eq(battle.enemies[0].intent().id, &"nada", "a emboscada foi perdida")


func test_lighting_too_early_makes_the_ambush_worse() -> void:
	var calm := _battle([_diver()])
	_defend_turn(calm)
	var normal: float = _of(_defend_turn(calm), Type.DAMAGE)[0].amount
	var burning := _battle([_diver()])
	burning.ground.apply(FloorData.Effect.SPILL)
	burning.act(BattleAction.light())
	burning.act(BattleAction.defend())
	assert_false(burning.can_reach(0), "ele mergulha por baixo do fogo")
	assert_false(burning.is_valid(BattleAction.light()))
	var life: float = burning.enemies[0].life
	var events := _defend_turn(burning)
	assert_almost_eq(_of(events, Type.DAMAGE)[0].amount, normal * 2.0, 0.01)
	assert_gt(life, 0.0)


func test_fire_does_not_burn_who_is_under_the_oil() -> void:
	var battle := _battle([_diver()])
	battle.ground.apply(FloorData.Effect.SPILL)
	battle.act(BattleAction.light())
	var before: float = battle.enemies[0].life
	battle.act(BattleAction.defend())
	assert_eq(battle.enemies[0].life, before)


func test_fire_skill_reaches_who_is_under_the_oil() -> void:
	var battle := _battle([_diver()], "binga")
	_defend_turn(battle)
	assert_false(battle.is_valid(BattleAction.use_skill(_skill(battle, &"jato"))))
	var spark := BattleAction.use_skill(_skill(battle, &"faisca"))
	assert_true(battle.is_valid(spark))
	var events := battle.act(spark)
	assert_eq(_of(events, Type.SURFACED).size(), 1)
	assert_eq(_of(events, Type.DAMAGE).size(), 1)


func test_there_is_always_something_to_do(hero_id: String = use_parameters(
	["dodo", "binga", "daniel", "gustavo", "serginho", "rael", "mauricio", "anderson", "pedro"]
)) -> void:
	var battle := _battle([_diver()], hero_id)
	_defend_turn(battle)
	assert_gt(battle.valid_actions().size(), 0)
	for action: BattleAction in battle.valid_actions():
		assert_true(action.skill == null or not action.skill.needs_target() or action.skill.floor_effect == FloorData.Effect.LIGHT)


func test_spirits_wait_while_everyone_is_under() -> void:
	var battle := _battle([_diver()], "daniel")
	battle.act(BattleAction.use_skill(_skill(battle, &"invocar")))
	battle.act(BattleAction.defend())
	assert_eq(_of(_defend_turn(battle), Type.SUMMON_ATTACK).size(), 0)
	assert_eq(battle.outcome, Battle.Outcome.ONGOING)
