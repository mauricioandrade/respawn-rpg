extends GutTest
## O que a mercadoria do Cogu muda na luta.

const Type := BattleEvent.Type

var _config: CampaignConfig = load("res://data/campaign_config.tres")


func _item(id: String) -> ItemData:
	return load("res://data/items/%s.tres" % id)


func _progress() -> HeroProgress:
	var progress := HeroProgress.new((load("res://data/heroes/binga.tres") as HeroData).battle, _config)
	progress.coins = 5000
	return progress


func _battle(progress: HeroProgress, move: EnemyMoveData = null, enemy_count: int = 1) -> Battle:
	var config: CombatConfig = (load("res://data/combat_config.tres") as CombatConfig).duplicate()
	config.min_variation = 1.0
	config.max_variation = 1.0
	if move == null:
		move = EnemyMoveData.new()
		move.id = &"golpe"
		move.power = 20.0
	var enemy := EnemyData.new()
	enemy.life = 1000.0
	enemy.attack = 20.0
	enemy.defense = 10.0
	enemy.moves = [move] as Array[EnemyMoveData]
	var enemies: Array[EnemyData] = []
	enemies.resize(enemy_count)
	enemies.fill(enemy)
	var rng := RandomNumberGenerator.new()
	rng.seed = 4
	var battle := Battle.new(progress.stats, progress.items, enemies, load("res://data/modes/aventura.tres"), config, rng)
	battle.enemies[0].focus()
	battle.start()
	return battle


func _of(events: Array[BattleEvent], type: Type) -> Array:
	return events.filter(func(event: BattleEvent) -> bool: return event.type == type)


func test_coffee_gives_magic_back_only_when_it_is_missing() -> void:
	var progress := _progress()
	progress.items = {_item("cafe_requentado"): 1}
	var battle := _battle(progress)
	var coffee := BattleAction.use_item(_item("cafe_requentado"))
	assert_false(battle.is_valid(coffee))
	battle.hero.magic = 0
	battle.act(coffee)
	assert_eq(battle.hero.magic, roundi(progress.stats.magic * 0.4))
	assert_eq(battle.items[_item("cafe_requentado")], 0)


func test_tea_takes_the_ailments_away() -> void:
	var progress := _progress()
	progress.items = {_item("cha_de_boldo"): 1}
	var battle := _battle(progress)
	var tea := BattleAction.use_item(_item("cha_de_boldo"))
	assert_false(battle.is_valid(tea), "não tem o que tirar")
	var ailment := AilmentData.new()
	ailment.status = &"tonto"
	ailment.turns = 3
	battle.hero.add_ailment(ailment)
	var events: Array[BattleEvent] = battle.act(tea)
	assert_eq(_of(events, Type.AILMENT_ENDED).size(), 1)
	assert_true(battle.hero.ailments.is_empty())


func test_firework_hits_the_chosen_one_and_breaks_the_spell() -> void:
	var progress := _progress()
	progress.items = {_item("rojao"): 1}
	var spell := EnemyMoveData.new()
	spell.id = &"magia"
	spell.power = 20.0
	spell.concentration = 0.5
	var battle := _battle(progress, spell, 2)
	var events: Array[BattleEvent] = battle.act(BattleAction.use_item(_item("rojao"), 1))
	assert_eq(battle.enemies[0].life, battle.enemies[0].max_life)
	assert_almost_eq(battle.enemies[1].max_life - battle.enemies[1].life, _item("rojao").power, 0.01)
	assert_eq(_of(events, Type.SPELL_BROKEN).size(), 1)
	assert_eq(battle.enemies[1].blocked, SkillData.IntentEffect.CANCEL)


func test_meals_change_the_blows() -> void:
	var plain := _battle(_progress())
	for id: StringName in [&"pastel_de_pimenta", &"caldo_de_mocoto"]:
		var progress := _progress()
		progress.eat(_config.meal_by_id(id))
		var fed := _battle(progress)
		var attack: SkillData = progress.stats.basic_attack
		if id == &"pastel_de_pimenta":
			var dealt: float = _of(fed.act(BattleAction.use_skill(attack, 0)), Type.DAMAGE)[0].amount
			assert_almost_eq(dealt / _of(plain.act(BattleAction.use_skill(attack, 0)), Type.DAMAGE)[0].amount, 1.06, 0.001)
		else:
			var life: float = plain.hero.life
			plain._hit_hero(0, plain.enemies[0].intent(), 20.0, 10.0)
			fed._hit_hero(0, fed.enemies[0].intent(), 20.0, 10.0)
			assert_almost_eq((fed.hero.max_life - fed.hero.life) / (life - plain.hero.life), 0.94, 0.001)


func test_extra_life_does_not_make_shared_blows_bigger() -> void:
	var move := EnemyMoveData.new()
	move.id = &"parte"
	move.life_ratio = 0.3
	var progress := _progress()
	var before: float = _battle(progress, move)._share_of_life(move)
	progress.eat(_config.meal_by_id(&"marmitex"))
	assert_almost_eq(_battle(progress, move)._share_of_life(move), before, 0.5)


func test_candle_lifts_him_once_and_burns_out() -> void:
	var progress := _progress()
	var candle: GearData = load("res://data/gear/vela_reserva.tres")
	progress.acquire(candle)
	var move := EnemyMoveData.new()
	move.id = &"fim"
	move.power = 9000.0
	var battle := _battle(progress, move)
	battle.act(BattleAction.defend())
	var events: Array[BattleEvent] = battle.act(BattleAction.defend())
	assert_eq(_of(events, Type.REVIVED).size(), 1)
	assert_true(_of(events, Type.DEATH).is_empty())
	assert_almost_eq(battle.hero.life, battle.hero.max_life * candle.revive_ratio, 0.01)
	battle.act(BattleAction.defend())
	battle.act(BattleAction.defend())
	assert_eq(battle.outcome, Battle.Outcome.DEFEAT, "só acende uma vez")
	assert_eq(battle.spent_gear, candle)
	progress.keep_from(battle)
	assert_true(progress.stats.gear.is_empty())
	assert_false(progress.can_acquire(candle), "não volta para a loja")


func test_candle_does_not_light_against_the_king() -> void:
	var progress := _progress()
	progress.acquire(load("res://data/gear/vela_reserva.tres"))
	var move := EnemyMoveData.new()
	move.id = &"fim"
	move.power = 9000.0
	var battle := _battle(progress, move)
	battle.enemies[0].data.denies_revival = true
	battle.act(BattleAction.defend())
	battle.act(BattleAction.defend())
	assert_eq(battle.outcome, Battle.Outcome.DEFEAT)
	assert_null(battle.spent_gear, "ela continua inteira")
	for hero: StringName in _config.heroes_to_finish:
		assert_true((load("res://data/enemies/rei_%s.tres" % hero) as EnemyData).denies_revival, hero)


func test_boots_and_recipe() -> void:
	var progress := _progress()
	progress.acquire(load("res://data/gear/bota_de_borracha.tres"))
	progress.acquire(load("res://data/gear/receita_do_avo.tres"))
	var battle := _battle(progress)
	assert_almost_eq(battle.hero.fire_multiplier(), 0.7, 0.001)
	battle.hero.life = 1.0
	battle.act(BattleAction.use_item(_item("pocao")))
	assert_almost_eq(battle.hero.life, 1.0 + battle.hero.max_life * 0.5, 0.01)
	assert_string_contains(_item("pocao").describe(progress.stats.item_life_bonus()), "50%")
