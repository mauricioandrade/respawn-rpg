extends GutTest
## O que a arma forjada muda na luta. Sem arma, tudo continua como antes.

const Type := BattleEvent.Type


func _path(id: String) -> WeaponPathData:
	return load("res://data/forge/paths/%s.tres" % id)


func _battle(hero_id: String, weapon: WeaponData = null) -> Battle:
	var config: CombatConfig = (load("res://data/combat_config.tres") as CombatConfig).duplicate()
	config.min_variation = 1.0
	config.max_variation = 1.0
	var hero: HeroBattleData = (load("res://data/heroes/%s.tres" % hero_id) as HeroData).battle.duplicate()
	hero.weapon = weapon
	hero.skills = hero.skills + hero.later_skills
	var move := EnemyMoveData.new()
	move.id = &"golpe"
	move.power = 20.0
	var enemy := EnemyData.new()
	enemy.life = 2000.0
	enemy.attack = 20.0
	enemy.defense = 10.0
	enemy.moves = [move] as Array[EnemyMoveData]
	var rng := RandomNumberGenerator.new()
	rng.seed = 4
	var battle := Battle.new(hero, {}, [enemy] as Array[EnemyData], load("res://data/modes/aventura.tres"), config, rng)
	battle.start()
	return battle


func _use(battle: Battle, id: String) -> Array[BattleEvent]:
	return battle.act(BattleAction.use_skill(load("res://data/skills/%s.tres" % id), 0))


func _hit(battle: Battle) -> float:
	var life: float = battle.enemies[0].life
	battle.act(BattleAction.use_skill(battle.hero.data.basic_attack, 0))
	return life - battle.enemies[0].life


func _blow(battle: Battle) -> float:
	battle._hit_hero(0, battle.enemies[0].intent(), 20.0, 10.0)
	return battle.hero.max_life - battle.hero.life


func test_fury_and_guard_trade_blows_for_protection() -> void:
	for id: String in ["dodo_furia", "dodo_guarda"]:
		for level: WeaponData in _path(id).levels + _path(id).tempered:
			assert_almost_eq(_hit(_battle("dodo", level)) / _hit(_battle("dodo")), level.hit_multiplier, 0.001, id)
			assert_almost_eq(_blow(_battle("dodo", level)) / _blow(_battle("dodo")), level.taken_multiplier, 0.001, id)


func test_starting_gauge_and_marks_are_there_from_the_first_turn() -> void:
	assert_eq(_battle("dodo", _path("dodo_oficio").at(3, false)).hero.gauge, 4)
	assert_eq(_battle("daniel", _path("daniel_oficio").at(1, false)).hero.gauge, 40)
	assert_eq(_battle("mauricio", _path("mauricio_oficio").at(2, false)).enemies[0].marks, 2)
	assert_eq(_battle("mauricio").enemies[0].marks, 0)


func test_soaked_target_takes_more() -> void:
	var weapon: WeaponData = _path("binga_oficio").at(3, false)
	var damage: Array[float] = []
	for worn: WeaponData in [weapon, null]:
		var battle := _battle("binga", worn)
		_use(battle, "jato")
		var life: float = battle.enemies[0].life
		_use(battle, "faisca")
		damage.append(life - battle.enemies[0].life)
	assert_almost_eq(damage[0] / damage[1], (2.0 + weapon.consumed_bonus) / 2.0, 0.001)


func test_spirits_stay_longer() -> void:
	var battle := _battle("daniel", _path("daniel_oficio").at(1, false))
	_use(battle, "invocar")
	var plain := _battle("daniel")
	_use(plain, "invocar")
	assert_eq(battle.hero.summons[0].turns_left, plain.hero.summons[0].turns_left + 1)


func test_arrows_never_miss_twice_in_a_row() -> void:
	var hero: BattleHero = _battle("gustavo", _path("gustavo_oficio").at(1, false)).hero
	var rng := RandomNumberGenerator.new()
	rng.seed = 9
	var was_crooked: bool = false
	var misses: int = 0
	for i: int in 200:
		hero.roll_aim(rng)
		var is_crooked: bool = hero.aim() == BattleHero.Aim.CROOKED
		assert_false(is_crooked and was_crooked)
		was_crooked = is_crooked
		misses += int(is_crooked)
	assert_gt(misses, 0, "ainda erra")


func test_hiding_protects_less_but_the_full_dodge_stays() -> void:
	var weapon: WeaponData = _path("serginho_oficio").at(1, false)
	var battle := _battle("serginho", weapon)
	_use(battle, "pega_no_fundo")
	assert_almost_eq(battle.hero.evasion, 0.35 + 0.05 * battle.hero.gauge - weapon.evasion_cut, 0.001)
	battle = _battle("serginho", weapon)
	_use(battle, "fim_de_expediente")
	assert_true(battle.hero.dodges_everything())


func test_each_bleeding_mark_hurts_more() -> void:
	var weapon: WeaponData = _path("rael_oficio").at(3, false)
	var damage: Array[float] = []
	for worn: WeaponData in [weapon, null]:
		var battle := _battle("rael", worn)
		battle.enemies[0].marks = 3
		var life: float = battle.enemies[0].life
		battle._marks_hurt()
		damage.append(life - battle.enemies[0].life)
	assert_almost_eq(damage[0] / damage[1], (0.075 + weapon.mark_ratio_bonus) / 0.075, 0.001)


func test_ink_comes_back_double_and_the_body_takes_less() -> void:
	var path: WeaponPathData = _path("anderson_oficio")
	var battle := _battle("anderson", path.at(2, false))
	battle.hero.inks.fill(0)
	battle.actions_left = 9
	_hit(battle)
	assert_eq(battle.hero.inks.reduce(func(sum: int, dose: int) -> int: return sum + dose), 1)
	_hit(battle)
	assert_eq(battle.hero.inks.reduce(func(sum: int, dose: int) -> int: return sum + dose), 3)
	assert_eq(battle.hero.dose_limit(), 2)
	assert_eq(_battle("anderson", path.at(2, true)).hero.dose_limit(), 3)


func test_cards_ahead_are_the_ones_that_come() -> void:
	var weapon: WeaponData = _path("pedro_oficio").at(3, false)
	var hand: CardHand = _battle("pedro", weapon).hero.hand
	var coming: Array[CardData] = hand.upcoming(1 + weapon.extra_visible_cards)
	assert_eq(coming.size(), 4)
	for card: CardData in coming:
		assert_eq(hand.next(), card)
		hand.take_next()


func test_shuffling_gives_less_magic_back() -> void:
	var restored: Array[int] = []
	for worn: WeaponData in [_path("pedro_oficio").at(1, false), null]:
		var battle := _battle("pedro", worn)
		battle.hero.magic = 5
		_use(battle, "embaralhar")
		restored.append(battle.hero.magic - 5)
	assert_eq(restored, [1, 3] as Array[int])
