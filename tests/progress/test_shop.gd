extends GutTest
## Bolsa, marmita, peça única e costura: comprar, gastar e salvar.

var _config: CampaignConfig = load("res://data/campaign_config.tres")
var _progress: HeroProgress


func before_each() -> void:
	_progress = HeroProgress.new((load("res://data/heroes/binga.tres") as HeroData).battle, _config)
	_progress.coins = 5000


func _fight() -> Battle:
	var rng := RandomNumberGenerator.new()
	rng.seed = 1
	var battle := Battle.new(
		_progress.stats, _progress.items, [load("res://data/enemies/lobo_cinzento.tres")] as Array[EnemyData],
		load("res://data/modes/aventura.tres"), load("res://data/combat_config.tres"), rng
	)
	battle.hero.enter_with(_progress.life, _progress.magic)
	return battle


func _reload() -> HeroProgress:
	var saved: Dictionary = JSON.parse_string(JSON.stringify(_progress.snapshot().to_dictionary()))
	var other := HeroProgress.new((load("res://data/heroes/binga.tres") as HeroData).battle, _config)
	other.restore(ProgressSnapshot.from_dictionary(saved))
	return other


func test_bag_has_four_slots_and_the_pocket_adds_one() -> void:
	var coffee: ItemData = _config.item_by_id(&"cafe_requentado")
	assert_eq(_progress.carried_items(), 3)
	_progress.buy(coffee)
	_progress.buy(coffee)
	assert_eq(_progress.items[coffee], 1, "só cabia mais um")
	_progress.acquire(load("res://data/gear/bolso_costurado.tres"))
	_progress.buy(coffee)
	assert_eq(_progress.items[coffee], 2)
	assert_eq(_progress.items[_config.item_by_id(&"pocao")], 3, "continuam três poções")


func test_meal_lasts_its_fights_and_a_new_one_replaces_it() -> void:
	var box: MealData = _config.meal_by_id(&"marmitex")
	var life: float = _progress.stats.life
	_progress.eat(box)
	assert_almost_eq(_progress.stats.life, life * box.life_multiplier, 1.0)
	assert_eq(_progress.life, _progress.stats.life, "a vida a mais já vem cheia")
	assert_false(_progress.can_eat(box), "acabou de comer")
	for i: int in box.fights - 1:
		_progress.keep_from(_fight())
	assert_eq(_progress.meal_fights, 1)
	assert_true(_progress.can_eat(box))
	assert_eq(_reload().meal, box)
	_progress.keep_from(_fight())
	assert_null(_progress.meal)
	assert_eq(_progress.stats.life, life)
	assert_lte(_progress.life, life)
	_progress.eat(box)
	_progress.eat(_config.meal_by_id(&"rapadura"))
	assert_eq(_progress.stats.life, life, "uma por vez")


func test_lucky_coin_pays_more() -> void:
	_progress.acquire(load("res://data/gear/moeda_da_sorte.tres"))
	var before: int = _progress.coins
	var battle := _fight()
	var expected: int = roundi(battle.enemies[0].data.coins * 1.1)
	assert_eq(_progress.win(battle).coins, expected)
	assert_eq(_progress.coins, before + expected)


func test_two_stitches_and_no_more() -> void:
	assert_false(_progress.can_stitch(), "não leva lembrança")
	var bottle: KeepsakeData = _config.keepsake_by_id(&"garrafa_de_whey")
	_progress.carry(bottle)
	var before: int = _progress.coins
	for price: int in _config.stitch_prices:
		assert_eq(_progress.stitch_price(), price)
		_progress.stitch()
	assert_eq(_progress.coins, before - 500)
	assert_false(_progress.can_stitch())
	assert_almost_eq(_progress.stats.keepsake.life_multiplier, 1.1, 0.001)
	assert_eq(_progress.keepsake, bottle)
	var other := _reload()
	assert_eq(other.stitches_on(bottle), 2)
	assert_eq(other.stats.life, _progress.stats.life)


func test_each_stitch_is_better_than_the_last() -> void:
	for keepsake: KeepsakeData in _config.keepsakes:
		assert_eq(keepsake.stitched.size(), _config.stitch_prices.size(), keepsake.id)
		var texts: Array[String] = [keepsake.description]
		for better: KeepsakeData in keepsake.stitched:
			assert_eq(better.id, keepsake.id)
			assert_does_not_have(texts, better.description)
			texts.append(better.description)


func test_gear_goes_to_the_save_and_old_saves_still_open() -> void:
	_progress.acquire(load("res://data/gear/receita_do_avo.tres"))
	assert_eq(_reload().stats.gear, _progress.stats.gear)
	var old: Dictionary = JSON.parse_string(JSON.stringify(_progress.snapshot().to_dictionary()))
	for key: String in ["meal", "meal_fights", "gear", "spent_gear", "stitches"]:
		old.erase(key)
	var opened := ProgressSnapshot.from_dictionary(old)
	assert_not_null(opened)
	assert_true(opened.gear.is_empty())
	old["gear"] = 3.0
	assert_null(ProgressSnapshot.from_dictionary(old))
