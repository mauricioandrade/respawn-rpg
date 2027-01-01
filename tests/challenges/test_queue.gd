extends GutTest
## A Fila dos Vencidos: o que passa de uma luta para a outra, a fogueira do meio e o registro.

const QUEUE: QueueData = preload("res://data/challenges/fila.tres")
const CONFIG: CampaignConfig = preload("res://data/campaign_config.tres")
const FILE: String = "user://test_desafios.json"
const BLOW_LIMIT: float = 0.6


func after_each() -> void:
	if FileAccess.file_exists(FILE):
		DirAccess.remove_absolute(FILE)


func _hero(id: StringName) -> HeroData:
	return load("res://data/heroes/%s.tres" % id)


func _campaign(id: StringName = &"pedro") -> HeroProgress:
	var progress := HeroProgress.new(_hero(id).battle, CONFIG)
	progress.level = 20
	progress.restore(progress.snapshot())
	progress.coins = 1000
	progress.acquire(CONFIG.gear[0])
	return progress


## Uma luta que acabou, com a vida e os itens dados.
func _battle(run: QueueRun, life: float, outcome: Battle.Outcome = Battle.Outcome.VICTORY) -> Battle:
	var battle := Battle.new(
		run.progress.stats, run.progress.items, [run.next_enemy()] as Array[EnemyData],
		load("res://data/modes/aventura.tres"), load("res://data/combat_config.tres"), RandomNumberGenerator.new()
	)
	battle.hero.life = life
	battle.outcome = outcome
	battle.turn = 10
	battle.items.clear()
	battle.spent_gear = CONFIG.gear[0]
	return battle


func test_each_hero_has_the_six_in_order(hero: StringName = use_parameters(WorldRooms.HEROES)) -> void:
	var run := QueueRun.new(QUEUE, _hero(hero), _campaign(hero).snapshot(), CONFIG)
	assert_eq(run.size(), 6)
	assert_eq(run.foe_at(3).id, StringName("rival_%s" % hero))
	assert_eq(run.foe_at(5).id, StringName("rei_%s" % hero))
	var general: SwappedRecordList = load("res://data/challenges/fichas.tres")
	assert_true(general.items.any(func(record: SwappedRecordData) -> bool: return record.owner == hero and record.enemy == run.foe_at(4)))
	for stage: QueueStageData in QUEUE.stages:
		var life: float = stage.source_for(hero).life
		var foe: EnemyData = stage.enemy_for(hero)
		assert_gt(foe.life, 0.0)
		assert_null(foe.talk)
		assert_eq(foe.attack, stage.attack if stage.attack > 0.0 else stage.source_for(hero).attack)
		assert_eq(foe.defense, stage.defense if stage.defense > 0.0 else stage.source_for(hero).defense)
		assert_eq(foe.broken_defense, stage.broken_defense if stage.broken_defense > 0.0 else stage.source_for(hero).broken_defense)
		assert_eq(stage.source_for(hero).life, life, "a ficha da campanha não muda")


func test_what_was_spent_stays_spent_until_the_campfire() -> void:
	var campaign := _campaign()
	var before: Dictionary = campaign.snapshot().to_dictionary()
	var run := QueueRun.new(QUEUE, _hero(&"pedro"), campaign.snapshot(), CONFIG)
	assert_eq(run.progress.life, run.progress.stats.life, "começa inteiro")
	for fight: int in 2:
		var battle := _battle(run, 30.0)
		battle.hero.magic = 2
		run.record(battle)
		var stats: HeroBattleData = run.progress.stats
		assert_almost_eq(run.progress.life, 30.0 + stats.life * CONFIG.victory_life_ratio, 0.01)
		assert_eq(run.progress.magic, 2 + roundi(stats.magic * CONFIG.victory_magic_ratio))
		assert_true(run.progress.items.is_empty())
		assert_true(run.progress.snapshot().gear.is_empty(), "a peça gasta fica gasta")
		assert_false(run.is_at_camp())
	run.record(_battle(run, 30.0))
	assert_true(run.is_at_camp())
	assert_eq(run.progress.life, run.progress.stats.life)
	assert_eq(run.progress.items, campaign.items)
	assert_eq(run.progress.snapshot().gear.size(), 1)
	assert_eq(run.turns, 30)
	for fight: int in 3:
		assert_false(run.is_finished())
		run.record(_battle(run, 30.0))
	assert_true(run.is_finished())
	assert_eq(run.turns, 60)
	assert_eq(run.progress.coins, campaign.coins, "a fila não paga")
	assert_eq(run.progress.experience, campaign.experience)
	assert_eq(campaign.snapshot().to_dictionary(), before)


func test_losing_ends_the_run() -> void:
	var run := QueueRun.new(QUEUE, _hero(&"pedro"), _campaign().snapshot(), CONFIG)
	run.record(_battle(run, 30.0, Battle.Outcome.DEFEAT))
	assert_true(run.is_lost)
	assert_eq(run.wins, 0)


## Os três primeiros batem mais forte que na campanha, mas nunca mais que o limite.
func test_no_blow_takes_more_than_the_limit(hero: StringName = use_parameters(WorldRooms.HEROES)) -> void:
	var config: CombatConfig = load("res://data/combat_config.tres")
	var stats: HeroBattleData = _campaign(hero).stats
	for stage: QueueStageData in QUEUE.stages.slice(0, 3):
		var foe: EnemyData = stage.enemy_for(hero)
		for move: EnemyMoveData in foe.all_moves():
			var blow: float = (move.power + 2.0 * move.power_per_use) * move.dry_multiplier * config.max_variation
			blow *= foe.attack / (foe.attack + stats.defense)
			assert_lte(blow / stats.life, BLOW_LIMIT, "%s / %s" % [hero, move.display_name])


func test_the_record_survives_the_file_and_garbage() -> void:
	var repository := ChallengeRepository.new(FILE)
	assert_eq(repository.read().best_turns(&"pedro"), 0)
	var record := ChallengeRecord.new()
	record.add(&"pedro", 90)
	record.add(&"pedro", 95)
	assert_eq(repository.write(record), OK)
	assert_eq(repository.read().best_turns(&"pedro"), 90)
	assert_true(repository.read().has_finished(&"pedro"))
	var broken := ChallengeRecord.from_dictionary({"queue_turns": {"pedro": -1.0, "dodo": "x", "rael": INF, "binga": 70.0}})
	assert_false(broken.has_finished(&"pedro"))
	assert_false(broken.has_finished(&"dodo"))
	assert_false(broken.has_finished(&"rael"))
	assert_eq(broken.best_turns(&"binga"), 70)
	assert_false(ChallengeRecord.from_dictionary({"queue_turns": []}).has_finished(&"binga"))


func test_the_first_three_come_back_stronger() -> void:
	for stage: QueueStageData in QUEUE.stages.slice(0, 3):
		assert_gt(stage.enemy_for(&"pedro").attack, stage.enemy.attack)
