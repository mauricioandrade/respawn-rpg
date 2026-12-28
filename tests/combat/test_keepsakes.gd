extends GutTest
## O que cada lembrança da Terra muda na luta.

const Type := BattleEvent.Type


func _keepsake(id: String) -> KeepsakeData:
	return load("res://data/keepsakes/%s.tres" % id)


func _battle(hero_id: String, keepsake: KeepsakeData = null, move: EnemyMoveData = null) -> Battle:
	var config: CombatConfig = (load("res://data/combat_config.tres") as CombatConfig).duplicate()
	config.min_variation = 1.0
	config.max_variation = 1.0
	var progress := HeroProgress.new(
		(load("res://data/heroes/%s.tres" % hero_id) as HeroData).battle, load("res://data/campaign_config.tres")
	)
	progress.carry(keepsake)
	if move == null:
		move = EnemyMoveData.new()
		move.id = &"golpe"
		move.power = 20.0
	var enemy := EnemyData.new()
	enemy.life = 1000.0
	enemy.attack = 20.0
	enemy.defense = 10.0
	enemy.moves = [move] as Array[EnemyMoveData]
	var rng := RandomNumberGenerator.new()
	rng.seed = 4
	return Battle.new(progress.stats, progress.items, [enemy] as Array[EnemyData], load("res://data/modes/aventura.tres"), config, rng)


func _of(events: Array[BattleEvent], type: Type) -> Array:
	return events.filter(func(event: BattleEvent) -> bool: return event.type == type)


func _hit(battle: Battle) -> float:
	var events: Array[BattleEvent] = battle.act(BattleAction.use_skill(battle.hero.data.basic_attack, 0))
	return _of(events, Type.DAMAGE)[0].amount


func _blow(battle: Battle) -> float:
	battle._hit_hero(0, battle.enemies[0].intent(), 20.0, 10.0)
	return battle.hero.max_life - battle.hero.life


## Dano de um golpe do herói, com a lembrança e sem ela.
func _ratio(id: String, prepare: Callable) -> float:
	var damage: Array[float] = []
	for keepsake: KeepsakeData in [_keepsake(id), null]:
		var battle := _battle("dodo", keepsake)
		battle.start()
		prepare.call(battle)
		damage.append(_hit(battle))
	return damage[0] / damage[1]


func test_cloth_pays_for_the_first_magic_only() -> void:
	var battle := _battle("binga", _keepsake("flanela_do_posto"))
	assert_eq(_of(battle.start(), Type.BOOST_ADDED).size(), 1)
	var spark: SkillData = load("res://data/skills/faisca.tres")
	battle.hero.magic = 0
	battle.act(BattleAction.use_skill(battle.hero.data.basic_attack, 0))
	assert_true(battle.hero.has_free_magic, "o ataque simples não gasta a vantagem")
	var events := battle.act(BattleAction.use_skill(spark, 0))
	assert_eq(_of(events, Type.BOOST_ENDED).size(), 1)
	assert_false(battle.is_valid(BattleAction.use_skill(spark, 0)), "a segunda é paga")


func test_cloth_does_not_pay_for_the_skill_that_spends_everything() -> void:
	var battle := _battle("binga", _keepsake("flanela_do_posto"))
	battle.hero.data.skills = [load("res://data/skills/completa_ai.tres")] as Array[SkillData]
	battle.start()
	battle.act(BattleAction.use_skill(battle.hero.data.skills[0], 0))
	assert_eq(battle.hero.magic, 0)
	assert_true(battle.hero.has_free_magic)


func test_credit_goes_before_the_cloth() -> void:
	var battle := _battle("gustavo", _keepsake("flanela_do_posto"))
	battle.hero.data.skills = [load("res://data/skills/fiado.tres"), load("res://data/skills/trem_desgovernado.tres")] as Array[SkillData]
	battle.start()
	battle.act(BattleAction.use_skill(battle.hero.data.skills[0], 0))
	battle.act(BattleAction.use_skill(battle.hero.data.skills[1], 0))
	assert_null(battle.hero.credit)
	assert_true(battle.hero.has_free_magic)


func test_red_pen_hurts_more_below_half_life() -> void:
	var pen: KeepsakeData = _keepsake("caneta_vermelha")
	assert_almost_eq(_ratio("caneta_vermelha", func(_battle: Battle) -> void: pass), 1.0, 0.001)
	var wound: Callable = func(battle: Battle) -> void: battle.enemies[0].life = battle.enemies[0].max_life * 0.5
	assert_almost_eq(_ratio("caneta_vermelha", wound), pen.wounded_multiplier, 0.001)


func test_headset_brings_magic_back_each_turn() -> void:
	var headset: KeepsakeData = _keepsake("headset")
	var battle := _battle("daniel", headset)
	battle.start()
	battle.hero.magic = 5
	battle.act(BattleAction.defend())
	battle.act(BattleAction.defend())
	assert_eq(battle.turn, 2)
	assert_eq(battle.hero.magic, 5 + headset.magic_per_turn)


func test_overdue_bill_cuts_both_ways() -> void:
	var bill: KeepsakeData = _keepsake("boleto_vencido")
	assert_almost_eq(_ratio("boleto_vencido", func(_battle: Battle) -> void: pass), bill.hit_multiplier, 0.001)
	assert_almost_eq(_blow(_battle_started("dodo", bill)) / _blow(_battle_started("dodo")), bill.taken_multiplier, 0.001)


func _battle_started(hero_id: String, keepsake: KeepsakeData = null, move: EnemyMoveData = null) -> Battle:
	var battle := _battle(hero_id, keepsake, move)
	battle.start()
	return battle


func test_bill_also_helps_the_spirits() -> void:
	var damage: Array[float] = []
	for keepsake: KeepsakeData in [_keepsake("boleto_vencido"), null]:
		var battle := _battle_started("daniel", keepsake)
		battle.hero.summons.append(ActiveSummon.new(load("res://data/skills/invocar.tres").summon))
		battle._summons_act(1.0)
		damage.append(battle.enemies[0].max_life - battle.enemies[0].life)
	assert_almost_eq(damage[0] / damage[1], _keepsake("boleto_vencido").hit_multiplier, 0.001)


func test_store_badge_improves_potions() -> void:
	var badge: KeepsakeData = _keepsake("cracha_do_mercado")
	var battle := _battle_started("dodo", badge)
	var potion: ItemData = load("res://data/items/pocao.tres")
	battle.hero.life = 1.0
	battle.act(BattleAction.use_item(potion))
	assert_almost_eq(battle.hero.life, 1.0 + battle.hero.max_life * potion.life_ratio * badge.item_multiplier, 0.01)


func test_photo_grows_with_missing_life() -> void:
	var photo: KeepsakeData = _keepsake("foto_da_ex")
	assert_almost_eq(_ratio("foto_da_ex", func(_battle: Battle) -> void: pass), 1.0, 0.001)
	var half: Callable = func(battle: Battle) -> void: battle.hero.life = battle.hero.max_life * 0.5
	assert_almost_eq(_ratio("foto_da_ex", half), 1.0 + photo.missing_life_bonus * 0.5, 0.001)


func test_stamp_only_helps_who_defends() -> void:
	var stamp: KeepsakeData = _keepsake("carimbo")
	assert_almost_eq(_blow(_battle_started("dodo", stamp)), _blow(_battle_started("dodo")), 0.001)
	var with_stamp := _battle_started("dodo", stamp)
	var without := _battle_started("dodo")
	with_stamp.hero.is_defending = true
	without.hero.is_defending = true
	assert_almost_eq(_blow(with_stamp) / _blow(without), stamp.defend_multiplier, 0.001)


func test_spare_cartridge_shortens_ailments_but_keeps_one_turn() -> void:
	var battle := _battle_started("dodo", _keepsake("cartucho_reserva"))
	var poison := AilmentData.new()
	poison.status = &"envenenado"
	poison.turns = 3
	battle.hero.add_ailment(poison)
	assert_eq(battle.hero.ailments[0].turns_left, 2)
	battle.hero.ailments[0].turns_left = 1
	battle.hero.add_ailment(poison)
	assert_eq(battle.hero.ailments[0].turns_left, 2, "repetir recomeça do mesmo ponto")
	var short := AilmentData.new()
	short.status = &"queimando"
	short.turns = 1
	battle.hero.add_ailment(short)
	assert_eq(battle.hero.ailments[1].turns_left, 1)


## Golpe que tira uma parte da vida não fica mais forte por causa da garrafa.
func test_bottle_gives_life_but_not_to_the_enemy() -> void:
	var move := EnemyMoveData.new()
	move.id = &"parte"
	move.life_ratio = 0.3
	var bottle: KeepsakeData = _keepsake("garrafa_de_whey")
	var strong := _battle_started("dodo", bottle, move)
	var plain := _battle_started("dodo", null, move)
	assert_almost_eq(strong.hero.max_life, plain.hero.max_life * bottle.life_multiplier, 0.6)
	assert_almost_eq(strong._share_of_life(move), plain._share_of_life(move), 0.2)
