extends GutTest
## A hora da conversa com o chefe e quando o herói solta uma frase.

const Moment := BattleLines.Moment

var _config: ChatterConfig = load("res://data/chatter_config.tres")


func _boss(talk_life: float) -> EnemyData:
	var move := EnemyMoveData.new()
	move.id = &"golpe"
	move.power = 1.0
	var boss := EnemyData.new()
	boss.life = 1000.0
	boss.attack = 1.0
	boss.defense = 10.0
	boss.moves = [move] as Array[EnemyMoveData]
	boss.talk = load("res://data/dialogues/1h_meio.tres")
	boss.talk_life = talk_life
	return boss


func _battle(boss: EnemyData) -> Battle:
	var rng := RandomNumberGenerator.new()
	rng.seed = 2
	var battle := Battle.new(
		(load("res://data/heroes/binga.tres") as HeroData).battle, {} as Dictionary[ItemData, int], [boss] as Array[EnemyData],
		load("res://data/modes/aventura.tres"), load("res://data/combat_config.tres"), rng
	)
	battle.start()
	return battle


## Passa um turno se defendendo e conta as conversas.
func _talks_in_a_turn(battle: Battle) -> int:
	var events: Array[BattleEvent] = battle.act(BattleAction.defend()) + battle.act(BattleAction.defend())
	return events.filter(func(event: BattleEvent) -> bool: return event.type == BattleEvent.Type.TALK).size()


func test_boss_talks_once_at_half_life() -> void:
	var battle := _battle(_boss(0.5))
	assert_eq(_talks_in_a_turn(battle), 0)
	battle.enemies[0].life = 500.0
	assert_eq(_talks_in_a_turn(battle), 1)
	assert_eq(_talks_in_a_turn(battle), 0)


func test_nobody_talks_from_the_bottom_of_the_oil() -> void:
	var battle := _battle(_boss(0.5))
	battle.enemies[0].life = 400.0
	battle.enemies[0].is_submerged = true
	assert_false(battle.enemies[0].starts_talk())
	battle.enemies[0].is_submerged = false
	assert_true(battle.enemies[0].starts_talk())


func _chatter(is_boss: bool, last: int, always: bool = true) -> BattleChatter:
	var config: ChatterConfig = _config.duplicate()
	if always:
		config.chances = {Moment.START: 1.0, Moment.LOW_LIFE: 1.0, Moment.SPELL_BROKEN: 1.0, Moment.VICTORY: 1.0}
	var rng := RandomNumberGenerator.new()
	rng.seed = 3
	return BattleChatter.new(load("res://data/battle_lines/dodo.tres"), config, is_boss, last, rng)


func test_one_line_per_fight_and_two_against_a_boss() -> void:
	for is_boss: bool in [false, true]:
		var chatter := _chatter(is_boss, BattleChatter.NOTHING)
		var said: Array[String] = []
		for moment: Moment in [Moment.START, Moment.LOW_LIFE, Moment.LOW_LIFE, Moment.SPELL_BROKEN, Moment.VICTORY]:
			var line: String = chatter.line_for(moment)
			if line != "":
				said.append(line)
		assert_eq(said.size(), _config.boss_limit if is_boss else _config.common_limit)


func test_next_fight_does_not_repeat_the_last_line() -> void:
	var first := _chatter(false, BattleChatter.NOTHING)
	assert_eq(first.line_for(Moment.START), "Peguem o caderno.")
	var second := _chatter(false, first.last_moment)
	assert_eq(second.line_for(Moment.START), "")
	assert_eq(second.line_for(Moment.VICTORY), "Aula encerrada.")


func test_he_is_quiet_when_the_dice_say_so() -> void:
	var spoke: int = 0
	var rng := RandomNumberGenerator.new()
	rng.seed = 9
	for i: int in 400:
		var chatter := BattleChatter.new(load("res://data/battle_lines/dodo.tres"), _config, false, BattleChatter.NOTHING, rng)
		spoke += int(chatter.line_for(Moment.START) != "")
	assert_between(spoke / 400.0, 0.28, 0.42)
