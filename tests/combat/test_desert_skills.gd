extends GutTest
## A habilidade que cada herói aprende na rota da região 3.

const Type := BattleEvent.Type


func _move(power: float) -> EnemyMoveData:
	var move := EnemyMoveData.new()
	move.id = &"golpe"
	move.power = power
	return move


func _battle(hero_id: String, count: int = 1, power: float = 20.0) -> Battle:
	var config: CombatConfig = (load("res://data/combat_config.tres") as CombatConfig).duplicate()
	config.min_variation = 1.0
	config.max_variation = 1.0
	var data: HeroBattleData = (load("res://data/heroes/%s.tres" % hero_id) as HeroData).battle.duplicate()
	data.skills = data.skills + data.later_skills
	var enemies: Array[EnemyData] = []
	for i: int in count:
		var enemy := EnemyData.new()
		enemy.life = 2000.0
		enemy.attack = 20.0
		enemy.defense = 10.0
		enemy.moves = [_move(power)] as Array[EnemyMoveData]
		enemies.append(enemy)
	var rng := RandomNumberGenerator.new()
	rng.seed = 4
	var battle := Battle.new(data, {}, enemies, load("res://data/modes/aventura.tres"), config, rng)
	battle.start()
	return battle


func _skill(id: String) -> SkillData:
	return load("res://data/skills/%s.tres" % id)


func _use(battle: Battle, id: String, target: int = 0, card: int = 0) -> Array[BattleEvent]:
	var action := BattleAction.use_skill(_skill(id), target, card)
	assert_true(battle.is_valid(action), id)
	return battle.act(action)


func _can_use(battle: Battle, id: String) -> bool:
	return battle.is_valid(BattleAction.use_skill(_skill(id), 0))


func _of(events: Array[BattleEvent], type: Type) -> Array:
	return events.filter(func(event: BattleEvent) -> bool: return event.type == type)


func _keys(events: Array[BattleEvent], type: Type) -> Array:
	return _of(events, type).map(func(event: BattleEvent) -> StringName: return event.key)


func test_open_book_returns_half_of_the_blow_for_one_turn() -> void:
	var plain := _battle("dodo")
	_use(plain, "espadada")
	var full: float = _of(_use(plain, "espadada"), Type.DAMAGE)[-1].amount
	var battle := _battle("dodo")
	_use(battle, "livro_aberto")
	var events := _use(battle, "espadada")
	assert_almost_eq(_of(events, Type.DAMAGE)[-1].amount, full * 0.5, 0.01)
	assert_almost_eq(_of(events, Type.PUNISHED)[0].amount, full * 0.5, 0.01)
	assert_eq(_of(events, Type.BARRIER_ENDED).size(), 1)
	_use(battle, "espadada")
	assert_eq(_of(_use(battle, "espadada"), Type.PUNISHED).size(), 0)


## O que volta é a metade do golpe inteiro, mesmo com ele defendendo.
func test_open_book_returns_the_same_while_defending() -> void:
	var returned: Array[float] = []
	for action: BattleAction in [BattleAction.defend(), BattleAction.use_skill(_skill("espadada"), 0)]:
		var battle := _battle("dodo")
		_use(battle, "livro_aberto")
		returned.append(_of(battle.act(action), Type.PUNISHED)[0].amount)
	assert_almost_eq(returned[0], returned[1], 0.01)


func test_full_tank_only_reaches_the_soaked() -> void:
	var battle := _battle("binga", 3)
	assert_false(_can_use(battle, "tanque_cheio"), "ninguém encharcado")
	battle.enemies[0].statuses.append(&"encharcado")
	battle.enemies[2].statuses.append(&"encharcado")
	var hits: Array = _of(_use(battle, "tanque_cheio"), Type.DAMAGE)
	assert_eq(hits.map(func(event: BattleEvent) -> int: return event.target), [0, 2])
	assert_eq(battle.enemies[0].statuses.size(), 0)


func test_full_tank_and_hot_saw_light_the_oil() -> void:
	for pair: Array in [["binga", "tanque_cheio"], ["rael", "serra_quente"]]:
		var battle := _battle(pair[0])
		battle.enemies[0].statuses.append(&"encharcado")
		battle._change_floor(FloorData.Effect.SPILL)
		assert_true(battle.ground.has_oil())
		_use(battle, pair[1])
		assert_true(battle.ground.is_burning(), pair[1])


func test_duo_makes_the_spirits_act_now_and_does_not_age_them() -> void:
	var battle := _battle("daniel")
	assert_false(_can_use(battle, "duo"), "sem espírito não há dupla")
	var normal: float = _of(_use(battle, "invocar"), Type.DAMAGE).size()
	assert_eq(normal, 0.0)
	var turns: int = battle.hero.summons[0].turns_left
	var events := _use(battle, "duo")
	var hits: Array = _of(events, Type.SUMMON_ATTACK)
	assert_eq(hits.size(), 2, "um pelo Duo e outro no fim do turno")
	var damage: Array = _of(events, Type.DAMAGE).filter(func(event: BattleEvent) -> bool: return event.target == 0)
	assert_almost_eq(damage[0].amount, damage[1].amount * 1.2, 0.01)
	assert_eq(battle.hero.summons[0].turns_left, turns - 1)


func test_credit_pays_the_next_skill_and_only_that_one() -> void:
	var battle := _battle("gustavo")
	battle.hero.magic = 0
	assert_false(_can_use(battle, "trem_desgovernado"))
	var events := _use(battle, "fiado")
	assert_eq(_keys(events, Type.BOOST_ADDED), [&"fiado"])
	assert_eq(battle.hero.gauge, 30)
	assert_eq(battle.actions_left, 2, "não gasta ação")
	assert_false(_can_use(battle, "fiado"), "não acumula")
	_use(battle, "flechada")
	assert_not_null(battle.hero.credit, "o ataque simples não custa magia e não gasta o fiado")
	assert_eq(_keys(_use(battle, "trem_desgovernado"), Type.BOOST_ENDED), [&"fiado"])
	assert_eq(battle.hero.magic, 0)
	assert_false(_can_use(battle, "trem_desgovernado"))


func test_restocking_fills_the_stock() -> void:
	var battle := _battle("serginho")
	battle.hero.gauge = 1
	_use(battle, "reposicao")
	assert_eq(battle.hero.gauge, battle.hero.data.gauge.maximum)


func test_hot_saw_bleeds_more_over_fire() -> void:
	var battle := _battle("rael")
	_use(battle, "serra_quente")
	assert_eq(battle.enemies[0].marks, 1)
	battle = _battle("rael")
	battle._change_floor(FloorData.Effect.SPILL)
	_use(battle, "serra_quente")
	assert_eq(battle.enemies[0].marks, 2, "o óleo que ela mesma acende já vale")


func test_habeas_corpus_clears_ailments_and_heals() -> void:
	var battle := _battle("mauricio")
	var ailment := AilmentData.new()
	ailment.status = &"intoxicado"
	ailment.turns = 3
	battle.hero.add_ailment(ailment)
	battle.hero.life = 10.0
	var events := _use(battle, "habeas_corpus")
	assert_eq(_keys(events, Type.AILMENT_ENDED), [&"intoxicado"])
	assert_true(battle.hero.ailments.is_empty())
	assert_almost_eq(battle.hero.life, 10.0 + battle.hero.max_life * 0.18, 0.01)


func test_draft_formulas_are_weaker_and_cost_one_ink() -> void:
	var full: SkillData = _skill("formula_vermelha")
	for way: SkillData in _skill("modo_rascunho").variants:
		assert_eq(way.ink_cost.reduce(func(sum: int, dose: int) -> int: return sum + dose), 1, way.display_name)
		assert_lt(way.power, full.variants[1].power)
	var battle := _battle("anderson")
	battle.hero.inks.assign([0, 1, 0])
	assert_false(_can_use(battle, "arremessar_vermelha"))
	_use(battle, "rascunho_vermelho")
	assert_eq(battle.hero.inks, [0, 0, 0] as Array[int])
	assert_false(_can_use(battle, "rascunho_azul"))


func test_heavy_load_strengthens_one_card_and_exposes_him() -> void:
	var plain := _battle("pedro")
	var normal: float = _of(_use(plain, "jogar_carta"), Type.DAMAGE)[0].amount
	var battle := _battle("pedro")
	var events := _use(battle, "carga_maxima")
	assert_eq(_keys(events, Type.BOOST_ADDED), [&"carga_maxima"])
	assert_eq(battle.actions_left, 2, "não gasta ação")
	assert_almost_eq(battle.hero.exposure, 0.15, 0.001)
	assert_false(_can_use(battle, "carga_maxima"), "não acumula")
	assert_almost_eq(_of(_use(battle, "jogar_carta"), Type.DAMAGE)[0].amount, normal * 1.5, 0.01)
	assert_null(battle.hero.charge)
