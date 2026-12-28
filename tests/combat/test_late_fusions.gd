extends GutTest
## A terceira e a quarta fusão de cada herói, criadas com as habilidades das regiões 3 e 4.

const Type := BattleEvent.Type
const HEROES: Array[String] = ["dodo", "binga", "daniel", "gustavo", "serginho", "rael", "mauricio", "anderson", "pedro"]


func _battle(hero_id: String, count: int = 1, power: float = 20.0) -> Battle:
	var config: CombatConfig = (load("res://data/combat_config.tres") as CombatConfig).duplicate()
	config.min_variation = 1.0
	config.max_variation = 1.0
	var data: HeroBattleData = (load("res://data/heroes/%s.tres" % hero_id) as HeroData).battle.duplicate()
	data.skills = data.skills + data.later_skills
	for fusion: FusionData in data.fusions:
		data.skills.append(fusion.result)
	var move := EnemyMoveData.new()
	move.id = &"golpe"
	move.power = power
	var enemies: Array[EnemyData] = []
	for i: int in count:
		var enemy := EnemyData.new()
		enemy.life = 2000.0
		enemy.attack = 20.0
		enemy.defense = 10.0
		enemy.moves = [move] as Array[EnemyMoveData]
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


func _can_use(battle: Battle, id: String, card: int = 0) -> bool:
	return battle.is_valid(BattleAction.use_skill(_skill(id), 0, card))


func _of(events: Array[BattleEvent], type: Type) -> Array:
	return events.filter(func(event: BattleEvent) -> bool: return event.type == type)


func _hits(events: Array[BattleEvent]) -> Array:
	return _of(events, Type.DAMAGE).filter(func(event: BattleEvent) -> bool: return event.source == BattleEvent.HERO)


func _end_turn(battle: Battle) -> Array[BattleEvent]:
	var events: Array[BattleEvent] = []
	var now: int = battle.turn
	while battle.turn == now and battle.outcome == Battle.Outcome.ONGOING:
		events.append_array(battle.act(BattleAction.defend()))
	return events


## Uma com a habilidade da região 3, outra com a da região 4.
func test_every_hero_has_the_two_late_fusions(hero: String = use_parameters(HEROES)) -> void:
	var data: HeroBattleData = (load("res://data/heroes/%s.tres" % hero) as HeroData).battle
	assert_eq(data.fusions.size(), 4)
	assert_eq(data.fusions[2].first, data.later_skills[2])
	assert_eq(data.fusions[3].first, data.later_skills[3])


func test_leak_soaks_everyone_and_spills_oil() -> void:
	var battle := _battle("binga", 2)
	_use(battle, "vazamento")
	assert_true(battle.ground.has_oil())
	for enemy: BattleEnemy in battle.enemies:
		assert_true(&"encharcado" in enemy.statuses)


func test_whole_pack_burns_everyone_but_never_restarts() -> void:
	var battle := _battle("binga", 2)
	_use(battle, "bituca_acesa", 0)
	var left: int = battle.enemies[0].curses[0].turns_left
	battle.enemies[0].curses[0].turns_left = left - 1
	battle.actions_left = 3
	_use(battle, "maco_inteiro")
	assert_true(battle.enemies[1].has_curse(&"bituca_acesa"))
	battle.hero.magic = 60
	assert_false(_can_use(battle, "maco_inteiro"), "já está em todos")
	var exploded: Array = _of(_end_turn(battle), Type.CURSE_HURT)
	assert_eq(exploded.size(), 1, "a primeira não recomeçou a contar")


func test_homework_returns_damage_and_gives_authority() -> void:
	var battle := _battle("dodo")
	battle.hero.gauge = 0
	_use(battle, "dever_de_casa")
	var plain := _battle("dodo")
	plain.hero.gauge = 0
	var events := _end_turn(battle)
	_end_turn(plain)
	assert_eq(_of(events, Type.PUNISHED).size(), 1)
	assert_not_null(battle.hero.barrier, "ainda vale no próximo turno")
	# O outro defendeu as duas ações, e este só uma.
	assert_gt(battle.hero.gauge, 0)
	battle.hero.gauge = 0
	battle.hero.is_defending = false
	battle._hit_hero(0, battle.enemies[0].intent(), 20.0, 0.0)
	battle._burn_on_barrier(0, 10.0)
	assert_eq(battle.hero.gauge, _skill("dever_de_casa").barrier.gauge_per_hit)


func test_make_up_exam_spends_all_and_heals() -> void:
	var battle := _battle("dodo")
	battle.hero.gauge = 5
	battle.hero.life = 20.0
	var damage: float = _hits(_use(battle, "recuperacao"))[0].amount
	assert_eq(battle.hero.gauge, 0)
	assert_almost_eq(battle.hero.life, 20.0 + damage * _skill("recuperacao").life_steal, 0.01)


func test_raid_fills_the_field_and_attacks_at_once() -> void:
	var battle := _battle("daniel")
	var events := _use(battle, "raid")
	assert_eq(battle.hero.summons.size(), 2)
	assert_eq(_of(events, Type.SUMMONED).size(), 2)
	assert_eq(_of(events, Type.SUMMON_ATTACK).size(), 2)
	battle.hero.magic = 60
	assert_false(_can_use(battle, "raid"), "o campo está cheio")
	battle.hero.summons.pop_back()
	assert_eq(_of(_use(battle, "raid"), Type.SUMMONED).size(), 1, "só completa")


func test_speedrun_needs_a_spirit_and_delays() -> void:
	var battle := _battle("daniel")
	assert_false(_can_use(battle, "speedrun"))
	_use(battle, "invocar")
	battle.hero.magic = 60
	battle.hero.summons.append(ActiveSummon.new(_skill("invocar").summon))
	battle.enemies[0]._just_skipped = false
	battle.enemies[0].blocked = SkillData.IntentEffect.NONE
	battle.actions_left = 2
	var events := _use(battle, "speedrun")
	assert_eq(_hits(events).size(), 1)
	assert_eq(_of(events, Type.SUMMON_ENDED).size(), 1)
	assert_eq(battle.enemies[0].blocked, SkillData.IntentEffect.DELAY)


func test_rolling_the_debt_keeps_half() -> void:
	var battle := _battle("gustavo")
	battle.hero.gauge = 80
	_use(battle, "rolar_a_divida")
	assert_eq(battle.hero.gauge, 40)


func test_runaway_guarantor_shelters_and_loads_the_arrow() -> void:
	var battle := _battle("gustavo")
	battle.hero.gauge = 0
	_use(battle, "o_fiador_fugiu")
	assert_eq(battle.hero.aim(), BattleHero.Aim.STRONG)
	assert_not_null(battle.hero.barrier)
	assert_eq(battle.hero.gauge, _skill("o_fiador_fugiu").gauge_gain)


func test_expired_lot_poisons_everyone() -> void:
	var battle := _battle("serginho", 2)
	battle.hero.gauge = 4
	_use(battle, "lote_vencido")
	assert_eq(battle.hero.gauge, 0)
	assert_eq(_of(_end_turn(battle), Type.CURSE_HURT).size(), 2)


func test_black_friday_makes_everyone_fragile() -> void:
	var battle := _battle("serginho", 2)
	battle.hero.gauge = 4
	_use(battle, "black_friday")
	for enemy: BattleEnemy in battle.enemies:
		assert_almost_eq(enemy.taken_multiplier(), _skill("black_friday").curse.taken_multiplier, 0.001)


func test_barbecue_marks_everyone_and_lights_the_oil() -> void:
	var battle := _battle("rael", 2)
	battle.ground.apply(FloorData.Effect.SPILL)
	battle.hero.gauge = 3
	_use(battle, "churrasco_de_domingo")
	assert_true(battle.ground.is_burning())
	assert_eq(battle.hero.gauge, 0)
	assert_eq(battle.enemies[0].marks, 4, "1, mais 2 da Rotação, mais 1 do fogo")
	assert_eq(battle.enemies[1].marks, 4)


func test_long_text_keeps_marks_and_weakens() -> void:
	var battle := _battle("rael")
	battle.enemies[0].marks = 3
	_use(battle, "textao")
	assert_almost_eq(battle.enemies[0].hit_multiplier(), 0.75, 0.001)
	_end_turn(battle)
	assert_eq(battle.enemies[0].marks, 4, "a marca nova entrou e nenhuma saiu")


func test_injunction_frees_heals_and_summons_everyone() -> void:
	var battle := _battle("mauricio", 2)
	battle.hero.life = 20.0
	var poison := AilmentData.new()
	poison.status = &"envenenado"
	poison.turns = 3
	battle.hero.add_ailment(poison)
	_use(battle, "liminar")
	assert_true(battle.hero.ailments.is_empty())
	assert_almost_eq(battle.hero.life, 20.0 + battle.hero.max_life * _skill("liminar").heal_ratio, 0.01)
	assert_eq(_of(_end_turn(battle), Type.PUNISHED).size(), 2)


func test_active_debt_grows_the_sentence_and_lowers_defense() -> void:
	var battle := _battle("mauricio")
	var defense: float = battle.enemies[0].defense()
	_use(battle, "divida_ativa")
	assert_almost_eq(battle.enemies[0].defense(), defense * 0.75, 0.001)
	var marks: int = _skill("divida_ativa").marks
	assert_eq(battle.enemies[0].marks, marks)
	_end_turn(battle)
	assert_eq(battle.enemies[0].marks, marks + 1)


func test_batch_printing_hits_everyone_for_one_dose_each() -> void:
	var battle := _battle("anderson", 2)
	assert_eq(_hits(_use(battle, "impressao_em_lote")).size(), 2)
	assert_eq(battle.hero.inks, [1, 1, 1] as Array[int])


func test_pirate_refill_turns_drinks_into_life() -> void:
	var battle := _battle("anderson")
	assert_false(_can_use(battle, "recarga_pirata"), "não bebeu nada")
	_use(battle, "beber_vermelha")
	battle.hero.life = 20.0
	var inks: Array[int] = battle.hero.inks.duplicate()
	_use(battle, "recarga_pirata")
	assert_true(battle.hero.drinks.is_empty())
	assert_eq(battle.hero.inks, inks, "aqui a tinta não volta")
	assert_gte(battle.hero.life + battle.hero.damage_taken, 20.0 + battle.hero.max_life * _skill("recarga_pirata").heal_per_drink - 0.01)


func test_drop_set_repeats_weaker_each_time() -> void:
	var battle := _battle("pedro")
	assert_false(_can_use(battle, "drop_set"), "ainda não jogou nenhuma")
	var red: CardData = load("res://data/cards/vermelha.tres")
	battle.hero.hand.last_played = red
	var events := _use(battle, "drop_set")
	var hits: Array = _hits(events)
	assert_eq(_of(events, Type.CARD_PLAYED).size(), 3)
	var skill: SkillData = _skill("drop_set")
	var second: float = 1.0 - skill.card_falloff / skill.card_strength
	assert_almost_eq(float(hits[1].amount) / hits[0].amount, second, 0.01)
	# A terceira é a mais fraca, mas fecha a trinca e sai em dobro.
	assert_almost_eq(float(hits[2].amount) / hits[0].amount, (2.0 * second - 1.0) * battle.hero.data.deck.same_multiplier, 0.01)


func test_full_workout_plays_the_hand_and_the_sleeve() -> void:
	var battle := _battle("pedro")
	assert_false(_can_use(battle, "treino_completo"), "manga vazia")
	_use(battle, "carta_na_manga", 0, 0)
	var kept: CardData = battle.hero.hand.sleeve
	var chosen: CardData = battle.hero.hand.at(1)
	assert_false(_can_use(battle, "treino_completo", CardHand.SLEEVE), "a da manga já vai junto")
	var played: Array = _of(_use(battle, "treino_completo", 0, 1), Type.CARD_PLAYED).map(func(event: BattleEvent) -> StringName: return event.key)
	assert_eq(played, [chosen.id, kept.id])
	assert_null(battle.hero.hand.sleeve)
