extends GutTest
## Regras da batalha, com variação travada em 1 para as contas serem exatas.

const SOAKED: StringName = &"encharcado"
const Type := BattleEvent.Type

var _potion: ItemData = load("res://data/items/pocao.tres")
var _boar: EnemyData = load("res://data/enemies/javali_de_musgo.tres")


func _hero(id: String) -> HeroBattleData:
	return (load("res://data/heroes/%s.tres" % id) as HeroData).battle


## O herói já com as habilidades que só aprende mais adiante.
func _trained(battle: Battle) -> Battle:
	battle.hero.data = battle.hero.data.duplicate()
	battle.hero.data.skills = battle.hero.data.skills + battle.hero.data.later_skills
	return battle


func _skill(id: String) -> SkillData:
	return load("res://data/skills/%s.tres" % id)


func _enemy(life: float, power: float = 20.0) -> EnemyData:
	var move := EnemyMoveData.new()
	move.id = &"golpe"
	move.power = power
	var enemy := EnemyData.new()
	enemy.life = life
	enemy.attack = 10.0
	enemy.defense = 10.0
	enemy.moves = [move]
	return enemy


func _battle(
	hero_id: String, enemies: Array[EnemyData], mode_id: String = "aventura", is_retry: bool = false
) -> Battle:
	var config: CombatConfig = (load("res://data/combat_config.tres") as CombatConfig).duplicate()
	config.min_variation = 1.0
	config.max_variation = 1.0
	var mode: ModeData = load("res://data/modes/%s.tres" % mode_id)
	var battle := Battle.new(
		_hero(hero_id), {_potion: 3}, enemies, mode, config, RandomNumberGenerator.new(), is_retry
	)
	battle.start()
	return battle


func _use(battle: Battle, id: String, target: int = 0) -> Array[BattleEvent]:
	return battle.act(BattleAction.use_skill(_skill(id), target))


func _types(events: Array[BattleEvent]) -> Array:
	return events.map(func(event: BattleEvent) -> int: return event.type)


func _damages(events: Array[BattleEvent], source: int) -> Array:
	return (
		events
		.filter(func(e: BattleEvent) -> bool: return e.type == Type.DAMAGE and e.source == source)
		.map(func(e: BattleEvent) -> String: return "%.2f" % e.amount)
	)


func test_enemies_act_after_two_actions() -> void:
	var battle := _battle("binga", [_enemy(500.0)])
	assert_eq(_damages(battle.act(BattleAction.defend()), 0), [])
	assert_eq(battle.actions_left, 1)
	assert_eq(_damages(_use(battle, "atacar"), 0).size(), 1)
	assert_eq(battle.turn, 2)
	assert_eq(battle.actions_left, 2)


func test_defending_reduces_damage_only_this_turn() -> void:
	var battle := _battle("binga", [_enemy(500.0)])
	# 20 * 10 / (10 + 14)
	battle.act(BattleAction.defend())
	assert_eq(_damages(_use(battle, "atacar"), 0), ["3.75"])
	_use(battle, "atacar")
	assert_eq(_damages(_use(battle, "atacar"), 0), ["8.33"])


func test_mode_changes_enemy_life_and_damage() -> void:
	var battle := _battle("binga", [_enemy(100.0)], "historia")
	assert_eq(battle.enemies[0].max_life, 85.0)
	battle.act(BattleAction.use_skill(_skill("reabastecer")))
	assert_eq(_damages(_use(battle, "reabastecer"), 0), ["6.25"])


func test_retry_gives_more_life_only_in_story_mode() -> void:
	assert_almost_eq(_battle("binga", [_boar], "historia", true).hero.life, 115.2, 0.001)
	assert_eq(_battle("binga", [_boar], "historia").hero.life, 96.0)
	assert_eq(_battle("binga", [_boar], "aventura", true).hero.life, 96.0)


func test_potion_heals_and_runs_out() -> void:
	var battle := _battle("binga", [_enemy(9999.0, 0.001)])
	battle.hero.life = 10.0
	var events := battle.act(BattleAction.use_item(_potion))
	assert_almost_eq(battle.hero.life, 48.4, 0.01)
	assert_true(Type.HEAL in _types(events))
	battle.act(BattleAction.use_item(_potion))
	battle.act(BattleAction.use_item(_potion))
	assert_eq(battle.hero.life, battle.hero.max_life, "a cura não passa do máximo")
	assert_false(battle.is_valid(BattleAction.use_item(_potion)))


func test_binga_soaks_then_doubles_spark() -> void:
	var battle := _battle("binga", [_boar])
	_use(battle, "jato")
	assert_true(SOAKED in battle.enemies[0].statuses)
	var events := _use(battle, "faisca")
	# O vapor seca o musgo antes do dano: 32 * 36 / (36 + 13) * 2
	assert_eq(_damages(events, BattleEvent.HERO), ["47.02"])
	assert_false(SOAKED in battle.enemies[0].statuses)
	assert_eq(battle.hero.magic, 52)
	assert_eq(_damages(_use(battle, "faisca"), BattleEvent.HERO), ["23.51"], "sem o estado, só o musgo seco")


func test_magic_limits_spark_and_refill_restores() -> void:
	var battle := _battle("binga", [_enemy(9999.0, 0.001)])
	battle.hero.magic = 7
	assert_false(battle.is_valid(BattleAction.use_skill(_skill("faisca"))))
	_use(battle, "reabastecer")
	assert_eq(battle.hero.magic, 31)


func test_dodo_earns_and_spends_authority() -> void:
	var battle := _battle("dodo", [_boar])
	var fail := BattleAction.use_skill(_skill("reprovado"))
	assert_false(battle.is_valid(fail))
	_use(battle, "espadada")
	battle.act(BattleAction.defend())
	assert_eq(battle.hero.gauge, 2, "uma do golpe e uma por defender e ser atingido")
	_use(battle, "espadada")
	assert_true(battle.is_valid(fail))
	battle.enemies[0].life = 120.0
	# (44 + 30 * metade da vida) * 24 / (24 + 18)
	assert_eq(_damages(battle.act(fail), BattleEvent.HERO), ["33.71"])
	assert_eq(battle.hero.gauge, 0)


func test_authority_stops_at_five() -> void:
	var battle := _battle("dodo", [_enemy(9999.0, 0.001)])
	for i: int in 8:
		_use(battle, "espadada")
	assert_eq(battle.hero.gauge, 5)


func test_daniel_spirits_attack_protect_and_leave() -> void:
	var battle := _battle("daniel", [_enemy(9999.0)])
	_use(battle, "invocar")
	var events := _use(battle, "invocar")
	assert_eq(_damages(events, BattleEvent.HERO).size(), 2)
	# 20 * 10 / (10 + 17) com dois espíritos absorvendo 12% cada
	assert_eq(_damages(events, 0), ["5.63"])
	assert_false(battle.is_valid(BattleAction.use_skill(_skill("invocar"))), "no máximo dois")
	for turn: int in 2:
		assert_eq(battle.hero.summons.size(), 2)
		_use(battle, "respira_fundo")
		_use(battle, "respira_fundo")
	assert_eq(battle.hero.summons.size(), 0, "atacam em três turnos e somem")


func test_tilt_strengthens_spirits() -> void:
	var battle := _battle("daniel", [_boar])
	battle.hero.gauge = 75
	_use(battle, "invocar")
	# 12 * (1 + 75 / 150) * 27 / (27 + 18)
	assert_eq(_damages(battle.act(BattleAction.defend()), BattleEvent.HERO), ["10.80"])


func test_full_tilt_loses_a_turn_and_drops_to_forty() -> void:
	var battle := _battle("daniel", [_enemy(9999.0, 0.001)])
	battle.hero.gauge = 90
	battle.act(BattleAction.defend())
	var events := battle.act(BattleAction.defend())
	assert_true(Type.TURN_LOST in _types(events))
	assert_eq(_damages(events, 0).size(), 2, "o inimigo age no turno perdido")
	assert_eq(battle.turn, 3)
	assert_eq(battle.actions_left, 2)
	assert_eq(battle.hero.gauge, 56, "40 mais o golpe do turno perdido")


func test_breathe_empties_tilt() -> void:
	var battle := _battle("daniel", [_boar])
	battle.hero.gauge = 80
	battle.hero.magic = 10
	_use(battle, "respira_fundo")
	assert_eq(battle.hero.gauge, 0)
	assert_eq(battle.hero.magic, 30)


func test_boar_announces_charge_before_the_player_acts() -> void:
	var battle := _battle("dodo", [_boar])
	for turn: int in 2:
		assert_false(battle.enemies[0].intent().is_heavy)
		battle.act(BattleAction.defend())
		var events := battle.act(BattleAction.defend())
		var intents := events.filter(func(e: BattleEvent) -> bool: return e.type == Type.INTENT)
		assert_eq(intents[0].key, &"investida" if turn == 1 else &"presada")
	assert_true(battle.enemies[0].intent().is_heavy)
	battle.act(BattleAction.defend())
	battle.act(BattleAction.defend())
	assert_false(battle.enemies[0].intent().is_heavy, "o ciclo recomeça")


func test_three_enemies_and_victory_only_at_the_last() -> void:
	var battle := _battle("binga", [_enemy(1.0), _enemy(1.0), _enemy(1.0)])
	_use(battle, "atacar", 1)
	assert_false(battle.is_valid(BattleAction.use_skill(_skill("atacar"), 1)), "alvo morto")
	var events := _use(battle, "atacar", 0)
	assert_eq(_damages(events, 2).size(), 1)
	assert_eq(_damages(events, 0).size(), 0, "morto não ataca")
	assert_eq(battle.outcome, Battle.Outcome.ONGOING)
	events = _use(battle, "atacar", 2)
	assert_eq(battle.outcome, Battle.Outcome.VICTORY)
	assert_eq(_types(events), [Type.ACTION, Type.DAMAGE, Type.DEATH, Type.FINISHED])
	assert_false(battle.is_valid(BattleAction.defend()), "acabou")


func test_defeat() -> void:
	var battle := _battle("binga", [_enemy(9999.0, 9999.0)])
	battle.act(BattleAction.defend())
	var events := battle.act(BattleAction.defend())
	assert_eq(battle.outcome, Battle.Outcome.DEFEAT)
	assert_eq(battle.hero.life, 0.0)
	assert_eq(_types(events).slice(-2), [Type.DEATH, Type.FINISHED])


func test_fleeing_takes_the_whole_turn_and_one_enemy_round() -> void:
	var battle := _battle("binga", [_enemy(500.0)])
	battle.act(BattleAction.defend())
	assert_false(battle.is_valid(BattleAction.flee()), "já gastou uma ação")
	battle.act(BattleAction.defend())
	var events := battle.act(BattleAction.flee())
	assert_eq(_damages(events, 0).size(), 1)
	assert_eq(battle.outcome, Battle.Outcome.FLED)


func test_cannot_flee_from_boss() -> void:
	assert_false(_battle("binga", [_boar]).is_valid(BattleAction.flee()))


func test_no_single_hit_takes_more_than_sixty_percent() -> void:
	for id: String in ["dodo", "binga", "daniel", "gustavo", "serginho", "rael", "mauricio"]:
		var battle := _battle(id, [_boar])
		for move: EnemyMoveData in _boar.moves:
			var worst: float = move.power * _boar.attack / (_boar.attack + battle.hero.data.defense) * 1.05
			assert_lte(worst, battle.hero.max_life * 0.6, "%s / %s" % [id, move.display_name])


func test_later_skills_stay_out_of_region_one() -> void:
	for id: String in ["dodo", "binga", "daniel", "gustavo", "serginho", "rael", "mauricio"]:
		var battle := _battle(id, [_boar])
		battle.hero.gauge = battle.hero.data.gauge.maximum if battle.hero.data.gauge != null else 0
		assert_eq(battle.hero.data.later_skills.size(), 1, id)
		for skill: SkillData in battle.hero.data.later_skills:
			assert_false(battle.is_valid(BattleAction.use_skill(skill)), "%s / %s" % [id, skill.display_name])


func test_silence_cancels_the_announced_move() -> void:
	var battle := _trained(_battle("dodo", [_boar]))
	var silence := BattleAction.use_skill(_skill("silencio_na_sala"))
	assert_false(battle.is_valid(silence), "custa 3 de Autoridade")
	battle.enemies[0].advance_intent()
	battle.enemies[0].advance_intent()
	assert_true(battle.enemies[0].intent().is_heavy)
	battle.hero.gauge = 3
	assert_true(Type.INTENT_BLOCKED in _types(battle.act(silence)))
	assert_false(battle.is_valid(silence), "já está sem ação")
	var events := battle.act(BattleAction.defend())
	assert_true(Type.TURN_SKIPPED in _types(events))
	assert_eq(_damages(events, 0), [])
	assert_false(battle.enemies[0].intent().is_heavy, "o golpe forte se perdeu")


func test_lag_only_postpones_the_move() -> void:
	var battle := _trained(_battle("daniel", [_boar]))
	battle.enemies[0].advance_intent()
	battle.enemies[0].advance_intent()
	_use(battle, "lag")
	assert_eq(_damages(battle.act(BattleAction.defend()), 0), [])
	assert_true(battle.enemies[0].intent().is_heavy, "ele ainda vai usar o mesmo golpe")


func test_nobody_loses_two_turns_in_a_row() -> void:
	var battle := _trained(_battle("daniel", [_enemy(9999.0, 0.001)]))
	var lag := BattleAction.use_skill(_skill("lag"))
	battle.act(lag)
	battle.act(BattleAction.defend())
	assert_false(battle.is_valid(lag))
	battle.act(BattleAction.defend())
	assert_eq(_damages(battle.act(BattleAction.defend()), 0).size(), 1)
	assert_true(battle.is_valid(lag), "depois de agir, pode levar de novo")


func test_puddle_soaks_everyone_still_standing() -> void:
	var battle := _trained(_battle("binga", [_enemy(500.0), _enemy(1.0), _enemy(500.0)]))
	_use(battle, "atacar", 1)
	var events := _use(battle, "poca")
	assert_eq(events[0].target, BattleEvent.ALL_ENEMIES)
	assert_eq(_damages(events, BattleEvent.HERO).size(), 2, "o morto não conta")
	assert_true(SOAKED in battle.enemies[0].statuses and SOAKED in battle.enemies[2].statuses)
	assert_eq(battle.hero.magic, battle.hero.data.magic - _skill("poca").magic_cost)


func test_puddle_can_win_the_battle() -> void:
	var battle := _trained(_battle("binga", [_enemy(1.0), _enemy(1.0)]))
	assert_eq(_types(_use(battle, "poca")).slice(-2), [Type.DEATH, Type.FINISHED])
	assert_eq(battle.outcome, Battle.Outcome.VICTORY)


func test_same_seed_gives_the_same_battle() -> void:
	var lives: Array[float] = []
	for attempt: int in 2:
		var rng := RandomNumberGenerator.new()
		rng.seed = 42
		var battle := Battle.new(
			_hero("dodo"), {}, [_boar], load("res://data/modes/aventura.tres") as ModeData,
			load("res://data/combat_config.tres") as CombatConfig, rng
		)
		battle.start()
		for i: int in 6:
			_use(battle, "espadada")
		lives.append(battle.enemies[0].life)
	assert_eq(lives[0], lives[1])
	assert_lt(lives[0], 240.0)


func test_steam_dries_the_moss_for_two_turns() -> void:
	var battle := _battle("binga", [_boar])
	var boar: BattleEnemy = battle.enemies[0]
	battle.hero.life = 9999.0
	_use(battle, "jato")
	assert_eq(boar.defense(), _boar.defense, "só molhar não basta")
	var types := _types(_use(battle, "faisca"))
	assert_lt(types.find(Type.SHELL_BROKEN), types.find(Type.DAMAGE), "seca antes do dano")
	assert_eq(boar.defense(), _boar.broken_defense)
	assert_false(Type.SHELL_RESTORED in types, "ainda vale no turno seguinte")
	battle.act(BattleAction.defend())
	types = _types(battle.act(BattleAction.defend()))
	assert_true(Type.SHELL_RESTORED in types)
	assert_eq(boar.defense(), _boar.defense)


func test_boss_hits_once_more_only_in_isekai_raiz() -> void:
	for mode: String in ["aventura", "isekai_raiz"]:
		var battle := _battle("dodo", [_boar], mode)
		battle.act(BattleAction.defend())
		var hits: int = _damages(battle.act(BattleAction.defend()), 0).size()
		assert_eq(hits, 2 if mode == "isekai_raiz" else 1, mode)
	var common := _battle("dodo", [_enemy(500.0)], "isekai_raiz")
	common.act(BattleAction.defend())
	assert_eq(_damages(common.act(BattleAction.defend()), 0).size(), 1, "inimigo comum não ganha golpe")


func _fused(battle: Battle) -> Battle:
	_trained(battle)
	battle.hero.data.skills.append(battle.hero.data.fusions[0].result)
	return battle


func test_every_hero_has_a_fusion_from_two_of_his_skills() -> void:
	for id: String in ["dodo", "binga", "daniel", "gustavo", "serginho", "rael", "mauricio", "anderson", "pedro"]:
		var data := _hero(id)
		assert_gt(data.fusions.size(), 0, id)
		var skills: Array[SkillData] = data.skills + data.later_skills
		for fusion: FusionData in data.fusions:
			assert_true(fusion.first in skills and fusion.second in skills, id)
			assert_false(fusion.result in skills, id)
			assert_not_null(fusion.lesson, id)


func test_short_circuit_doubles_only_on_the_soaked() -> void:
	var battle := _fused(_battle("binga", [_enemy(9999.0, 0.001), _enemy(9999.0, 0.001)]))
	battle.enemies[1].statuses.append(SOAKED)
	var damages := _damages(_use(battle, "curto_circuito"), BattleEvent.HERO)
	assert_almost_eq(float(damages[1]), float(damages[0]) * 2.0, 0.02)
	assert_false(SOAKED in battle.enemies[1].statuses)


func test_expulsion_cancels_and_hurts() -> void:
	var battle := _fused(_battle("dodo", [_enemy(9999.0)]))
	battle.hero.gauge = 5
	var events := _use(battle, "expulso_de_sala")
	assert_eq(_damages(events, BattleEvent.HERO).size(), 1)
	assert_true(Type.INTENT_BLOCKED in _types(events))
	assert_eq(_damages(battle.act(BattleAction.defend()), 0).size(), 0, "perdeu a vez")


func test_bugged_spirit_delays_but_never_twice_in_a_row() -> void:
	var battle := _fused(_battle("daniel", [_boar]))
	battle.hero.gauge = 0
	_use(battle, "espirito_bugado")
	var events := battle.act(BattleAction.defend())
	assert_true(Type.INTENT_BLOCKED in _types(events))
	assert_eq(_damages(events, 0).size(), 0, "perdeu a vez")
	assert_eq(battle.enemies[0].intent().id, _boar.moves[0].id, "o golpe ficou para depois")
	battle.act(BattleAction.defend())
	assert_eq(_damages(battle.act(BattleAction.defend()), 0).size(), 1, "agora ele bate")


func test_different_spirits_share_the_field() -> void:
	var battle := _fused(_battle("daniel", [_enemy(9999.0)]))
	_use(battle, "invocar")
	var damages := _damages(_use(battle, "espirito_bugado"), BattleEvent.HERO)
	assert_almost_eq(float(damages[0]) / float(damages[1]), 12.0 / 7.0, 0.01)
	assert_false(battle.is_valid(BattleAction.use_skill(_skill("invocar"))), "o limite é dos dois juntos")
	battle.act(BattleAction.defend())
	var events := battle.act(BattleAction.defend())
	var ended: Array = events.filter(func(event: BattleEvent) -> bool: return event.type == Type.SUMMON_ENDED)
	assert_eq(ended.size(), 1)
	assert_eq(ended[0].amount, 1.0, "o bugado sai antes")
	assert_eq(battle.hero.summons.size(), 1)


## Deixa a próxima flecha como o teste precisa.
func _aim(battle: Battle, is_straight: bool) -> void:
	battle.hero._next_is_straight = is_straight


func _of(events: Array[BattleEvent], type: BattleEvent.Type) -> Array[BattleEvent]:
	return events.filter(func(event: BattleEvent) -> bool: return event.type == type)


func test_gustavo_sees_the_next_arrow_before_shooting() -> void:
	var battle := _battle("gustavo", [_enemy(9999.0, 0.001), _enemy(9999.0, 0.001)])
	for shot: int in 30:
		var shown: BattleHero.Aim = battle.hero.aim()
		var events := _use(battle, "flechada")
		var hit: int = _of(events, Type.DAMAGE)[0].target
		assert_eq(hit, 1 if shown == BattleHero.Aim.CROOKED else 0, "sai como estava anunciado")
		assert_eq(int(_of(events, Type.AIM_CHANGED)[0].amount), battle.hero.aim(), "e já mostra a seguinte")


func test_crooked_arrow_hits_someone_else_or_comes_back_weak() -> void:
	var battle := _battle("gustavo", [_enemy(9999.0, 0.001), _enemy(1.0), _enemy(9999.0, 0.001)])
	_aim(battle, true)
	_use(battle, "flechada", 1)
	_aim(battle, false)
	var events := _use(battle, "flechada", 2)
	assert_eq(_of(events, Type.RICOCHET)[0].target, 0, "pula quem já caiu")
	var alone := _battle("gustavo", [_enemy(9999.0, 0.001)])
	_aim(alone, true)
	var straight := float(_damages(_use(alone, "flechada"), BattleEvent.HERO)[0])
	_aim(alone, false)
	events = _use(alone, "flechada")
	assert_eq(_of(events, Type.RICOCHET)[0].target, 0)
	assert_almost_eq(float(_damages(events, BattleEvent.HERO)[0]), straight * 0.5, 0.01)


func test_never_more_than_two_crooked_arrows_in_a_row() -> void:
	var battle := _battle("gustavo", [_enemy(99999.0, 0.001)])
	var in_a_row: int = 0
	var straight: int = 0
	for shot: int in 200:
		in_a_row = in_a_row + 1 if battle.hero.aim() == BattleHero.Aim.CROOKED else 0
		straight += int(in_a_row == 0)
		assert_lte(in_a_row, 2)
		_use(battle, "flechada")
	assert_between(straight, 80, 140, "erra bastante, mas nem sempre")


func test_aiming_makes_two_arrows_straight() -> void:
	var battle := _battle("gustavo", [_enemy(9999.0, 0.001)])
	_aim(battle, false)
	_use(battle, "agora_vai")
	for shot: int in 2:
		assert_eq(battle.hero.aim(), BattleHero.Aim.STRAIGHT)
		assert_eq(_of(_use(battle, "flechada"), Type.RICOCHET).size(), 0)
	assert_eq(battle.hero.steady_shots, 0)


func test_loan_buys_one_strong_arrow() -> void:
	var battle := _battle("gustavo", [_enemy(9999.0, 0.001)])
	_aim(battle, true)
	var normal := float(_damages(_use(battle, "flechada"), BattleEvent.HERO)[0])
	_aim(battle, false)
	_use(battle, "pega_emprestado")
	assert_eq(battle.hero.gauge, 35)
	assert_eq(battle.hero.aim(), BattleHero.Aim.STRONG)
	assert_almost_eq(float(_damages(_use(battle, "flechada"), BattleEvent.HERO)[0]), normal * 2.5, 0.02)
	assert_eq(battle.hero.gauge, 23, "a flechada abate um pouco")
	assert_eq(battle.hero.shot_multiplier, 1.0)


func test_collectors_charge_life_but_never_kill() -> void:
	var battle := _battle("gustavo", [_enemy(9999.0, 0.001)])
	battle.hero.gauge = 60
	assert_eq(_of(_use(battle, "pega_emprestado"), Type.LIFE_CHARGED).size(), 0, "95 ainda não estoura")
	var events := _use(battle, "pega_emprestado")
	assert_almost_eq(_of(events, Type.LIFE_CHARGED)[0].amount, battle.hero.max_life * 0.3, 0.01)
	assert_eq(battle.hero.gauge, 0, "conta paga")
	battle.hero.life = 5.0
	battle.hero.gauge = 80
	_use(battle, "pega_emprestado")
	assert_eq(battle.hero.life, 1.0)


func test_dead_enemy_ends_the_fight_before_the_collectors_come() -> void:
	var battle := _fused(_battle("gustavo", [_enemy(1.0)]))
	battle.hero.gauge = 90
	var events := _use(battle, "calote_geral")
	assert_eq(battle.outcome, Battle.Outcome.VICTORY)
	assert_eq(_of(events, Type.LIFE_CHARGED).size(), 0)


func test_serginho_cuts_twice_and_stocks_two_cans() -> void:
	var battle := _battle("serginho", [_enemy(9999.0, 0.001)])
	var plain := _damages(_use(battle, "estiletada"), BattleEvent.HERO)
	assert_eq(plain.size(), 2)
	assert_eq(battle.hero.gauge, 2)
	_use(battle, "etiqueta")
	assert_true(&"etiquetado" in battle.enemies[0].statuses)
	var tagged := _damages(_use(battle, "estiletada"), BattleEvent.HERO)
	assert_almost_eq(float(tagged[0]), float(plain[0]) * 2.0, 0.02)
	assert_almost_eq(float(tagged[1]), float(plain[1]) * 2.0, 0.02, "os dois cortes são o mesmo golpe")
	assert_false(&"etiquetado" in battle.enemies[0].statuses)


func test_second_cut_does_not_hit_a_fallen_enemy() -> void:
	var battle := _battle("serginho", [_enemy(1.0), _enemy(500.0)])
	var events := _use(battle, "estiletada")
	assert_eq(_damages(events, BattleEvent.HERO).size(), 1)
	assert_eq(_of(events, Type.DEATH).size(), 1)


func test_hiding_protects_more_with_a_taller_pile() -> void:
	var taken: Array[float] = []
	for stock: int in [0, 4]:
		var battle := _battle("serginho", [_enemy(9999.0)])
		battle.hero.gauge = stock
		_use(battle, "pega_no_fundo")
		assert_eq(battle.hero.gauge, stock + 2)
		var damage := _damages(_use(battle, "etiqueta"), 0)
		taken.append(float(damage[0]))
		assert_eq(battle.hero.evasion, 0.0, "só vale neste turno")
	# 20 * 10 / (10 + 17), passando 55% e 35%
	assert_almost_eq(taken[0], 20.0 * 10.0 / 27.0 * 0.55, 0.01)
	assert_almost_eq(taken[1], 20.0 * 10.0 / 27.0 * 0.35, 0.01)


func test_hiding_and_defending_do_not_add_up() -> void:
	var battle := _battle("serginho", [_enemy(9999.0)])
	battle.act(BattleAction.defend())
	assert_almost_eq(float(_damages(_use(battle, "pega_no_fundo"), 0)[0]), 20.0 * 10.0 / 27.0 * 0.45, 0.01)


func test_pile_falls_on_everyone_and_empties_the_stock() -> void:
	var battle := _trained(_battle("serginho", [_enemy(9999.0, 0.001), _enemy(9999.0, 0.001)]))
	assert_false(battle.is_valid(BattleAction.use_skill(_skill("pilha_de_refri"))), "sem lata não tem pilha")
	battle.hero.gauge = 3
	var small := _damages(_use(battle, "pilha_de_refri"), BattleEvent.HERO)
	assert_eq(small.size(), 2)
	assert_eq(battle.hero.gauge, 0)
	battle.hero.gauge = 6
	var tall := _damages(_use(battle, "pilha_de_refri"), BattleEvent.HERO)
	assert_almost_eq(float(tall[0]), float(small[0]) * 2.0, 0.02)


func test_clearance_sale_leaves_everyone_tagged() -> void:
	var battle := _fused(_battle("serginho", [_enemy(9999.0, 0.001), _enemy(9999.0, 0.001)]))
	battle.hero.gauge = 4
	_use(battle, "queima_de_estoque")
	for enemy: BattleEnemy in battle.enemies:
		assert_true(&"etiquetado" in enemy.statuses)


func test_saw_speeds_up_when_attacking_and_slows_when_defending() -> void:
	var battle := _battle("rael", [_enemy(9999.0, 0.001)])
	_use(battle, "serrada")
	_use(battle, "serrada")
	assert_eq(battle.hero.gauge, 2)
	battle.act(BattleAction.defend())
	assert_eq(battle.hero.gauge, 1)


func test_faster_saw_leaves_more_marks_and_cuts_deeper() -> void:
	var damages: Array[float] = []
	for speed: int in [0, 3]:
		var battle := _battle("rael", [_enemy(9999.0, 0.001)])
		battle.hero.gauge = speed
		damages.append(float(_damages(_use(battle, "corte_serrado"), BattleEvent.HERO)[0]))
		assert_eq(battle.enemies[0].marks, 1 + speed)
		assert_eq(battle.hero.gauge, 0, "o corte freia a serra")
	assert_gt(damages[1], damages[0] * 2.0)


func test_bleeding_hurts_before_the_enemy_acts_and_fades() -> void:
	var battle := _battle("rael", [_enemy(9999.0)])
	battle.enemies[0].marks = 3
	battle.act(BattleAction.defend())
	var events := battle.act(BattleAction.defend())
	var bleed := _of(events, Type.MARKS_HURT)
	assert_almost_eq(bleed[0].amount, battle.hero.data.attack * battle.hero.data.marks.attack_ratio_per_mark * 3.0, 0.01)
	assert_lt(events.find(bleed[0]), events.find(_of(events, Type.ACTION)[0]))
	assert_eq(battle.enemies[0].marks, 2)


func test_bleeding_can_win_the_fight() -> void:
	var battle := _battle("rael", [_enemy(2.0)])
	battle.enemies[0].marks = 5
	battle.act(BattleAction.defend())
	var events := battle.act(BattleAction.defend())
	assert_eq(battle.outcome, Battle.Outcome.VICTORY)
	assert_eq(_of(events, Type.ACTION).size(), 0, "caiu antes de bater")


func test_pulling_the_cord_leaves_him_exposed_for_one_turn() -> void:
	var battle := _battle("rael", [_enemy(9999.0)])
	_use(battle, "puxar_a_corda")
	assert_eq(battle.hero.gauge, 3)
	var exposed := float(_damages(_use(battle, "serrada"), 0)[0])
	_use(battle, "serrada")
	var normal := float(_damages(_use(battle, "serrada"), 0)[0])
	assert_almost_eq(exposed, normal * 1.05, 0.01)


func test_rejected_flirt_weakens_only_the_next_hit() -> void:
	var battle := _battle("rael", [_enemy(9999.0)])
	_use(battle, "cantada")
	var weak := float(_damages(_use(battle, "serrada"), 0)[0])
	assert_false(battle.enemies[0].has_curse(&"distraido"))
	_use(battle, "serrada")
	assert_almost_eq(weak, float(_damages(_use(battle, "serrada"), 0)[0]) * 0.65, 0.01)


func test_final_cut_spends_the_marks() -> void:
	var battle := _trained(_battle("rael", [_enemy(9999.0, 0.001)]))
	var plain := float(_damages(_use(battle, "corte_final"), BattleEvent.HERO)[0])
	battle.enemies[0].marks = 5
	battle.hero.magic = 30
	var marked := float(_damages(_use(battle, "corte_final"), BattleEvent.HERO)[0])
	assert_almost_eq(marked, plain * 67.5 / 25.0, 0.02)
	assert_eq(battle.enemies[0].marks, 0)


func test_summoned_enemy_pays_for_hitting() -> void:
	var battle := _battle("mauricio", [_enemy(9999.0)])
	_use(battle, "intimacao")
	assert_true(battle.enemies[0].has_curse(&"intimado"))
	var events := battle.act(BattleAction.defend())
	assert_eq(_of(events, Type.PUNISHED).size(), 1)
	assert_eq(battle.enemies[0].marks, 3)
	assert_false(battle.enemies[0].has_curse(&"intimado"))


func test_summons_waits_while_the_enemy_is_locked_up() -> void:
	var battle := _trained(_battle("mauricio", [_enemy(9999.0)]))
	_use(battle, "intimacao")
	assert_eq(_of(_use(battle, "prisao_preventiva"), Type.PUNISHED).size(), 0)
	assert_true(battle.enemies[0].has_curse(&"intimado"), "quem não bateu continua intimado")


func test_punishment_can_win_the_fight() -> void:
	var battle := _battle("mauricio", [_enemy(5.0)])
	_use(battle, "intimacao")
	battle.act(BattleAction.defend())
	assert_eq(battle.outcome, Battle.Outcome.VICTORY)


func test_aggravated_enemy_has_less_defense_for_three_turns() -> void:
	var battle := _battle("mauricio", [_enemy(9999.0, 0.001)])
	_use(battle, "agravante")
	assert_almost_eq(battle.enemies[0].defense(), 5.0, 0.01)
	assert_eq(battle.enemies[0].marks, 2)
	for i: int in 5:
		assert_true(battle.enemies[0].has_curse(&"agravado"))
		battle.act(BattleAction.defend())
	assert_almost_eq(battle.enemies[0].defense(), 10.0, 0.01)


func test_sentence_grows_with_the_years_and_spends_them() -> void:
	var battle := _battle("mauricio", [_enemy(9999.0, 0.001)])
	var plain := float(_damages(_use(battle, "sentenca"), BattleEvent.HERO)[0])
	battle.enemies[0].marks = 9
	_use(battle, "martelada")
	assert_eq(battle.enemies[0].marks, 10, "dez anos é a pena máxima")
	var heavy := float(_damages(_use(battle, "sentenca"), BattleEvent.HERO)[0])
	assert_almost_eq(heavy, plain * 55.0 / 10.0, 0.05)
	assert_eq(battle.enemies[0].marks, 0)


func _known(battle: Battle, id: String) -> SkillData:
	for skill: SkillData in battle._usable_skills():
		if skill.id == id:
			return skill
	return null


func _give_cards(battle: Battle, ids: Array[StringName]) -> void:
	var deck: Array[CardData] = battle.hero.data.deck.cards
	battle.hero.hand.cards.clear()
	for id: StringName in ids:
		battle.hero.hand.cards.append(deck[deck.find_custom(func(card: CardData) -> bool: return card.id == id)])


func _play(battle: Battle, place: int, target: int = 0) -> Array[BattleEvent]:
	return battle.act(BattleAction.use_skill(battle.hero.data.basic_attack, target, place))


func test_formula_spends_ink_and_the_basic_attack_refills_the_scarcest() -> void:
	var battle := _battle("anderson", [_enemy(9999.0, 0.001)])
	assert_eq(battle.hero.inks, [2, 2, 2] as Array[int])
	_use(battle, "arremessar_vermelha")
	assert_eq(battle.hero.inks, [2, 1, 1] as Array[int])
	_use(battle, "jato_de_tinta")
	assert_eq(battle.hero.inks, [2, 2, 1] as Array[int], "empate: a primeira")
	battle.hero.inks = [0, 0, 1]
	assert_false(battle.is_valid(BattleAction.use_skill(_skill("arremessar_azul"))))
	_use(battle, "trocar_cartucho")
	assert_eq(battle.hero.inks, [2, 2, 2] as Array[int])


func test_formula_is_used_only_by_drinking_or_throwing() -> void:
	var battle := _battle("anderson", [_enemy(9999.0, 0.001)])
	assert_false(battle.is_valid(BattleAction.use_skill(_skill("formula_vermelha"))))
	assert_true(battle.is_valid(BattleAction.use_skill(_skill("beber_vermelha"))))
	assert_false(battle.is_valid(BattleAction.use_skill(_skill("beber_verde"))), "ainda não aprendeu")


func test_drinks_raise_attack_and_defense_until_they_wear_off() -> void:
	var battle := _battle("anderson", [_enemy(9999.0, 0.001)])
	var drink: DrinkData = _skill("beber_vermelha").drink
	_use(battle, "beber_vermelha")
	assert_almost_eq(battle.hero.attack(), battle.hero.data.attack * drink.attack_multiplier, 0.01)
	_use(battle, "beber_azul")
	assert_gt(battle.hero.defense(), battle.hero.data.defense)
	for action: int in (drink.turns - 1) * 2:
		assert_false(battle.hero.drinks.is_empty())
		battle.act(BattleAction.defend())
	assert_eq(battle.hero.attack(), battle.hero.data.attack)
	assert_eq(battle.hero.defense(), battle.hero.data.defense)


func test_green_drink_heals_every_turn() -> void:
	var battle := _trained(_battle("anderson", [_enemy(9999.0, 0.001)]))
	battle.hero.life = 20.0
	_use(battle, "beber_verde")
	var heals := _of(battle.act(BattleAction.defend()), Type.HEAL)
	assert_eq(heals.size(), 1)
	assert_almost_eq(heals[0].amount, battle.hero.max_life * _skill("beber_verde").drink.heal_ratio, 0.01)


func test_fourth_dose_makes_him_sick() -> void:
	var battle := _battle("anderson", [_enemy(9999.0, 0.001)])
	for dose: int in 3:
		battle.hero.drinks.append(ActiveDrink.new(_skill("beber_azul").drink))
	var events := _use(battle, "beber_vermelha")
	assert_eq(_of(events, Type.OVERDOSE).size(), 1)
	assert_eq(_of(events, Type.DRINK_ENDED).size(), 3)
	assert_true(battle.hero.drinks.is_empty())
	assert_eq(battle.turn, 2, "a segunda ação do turno foi perdida")
	assert_eq(battle.actions_left, 2)
	battle.act(BattleAction.defend())
	for dose: int in 3:
		battle.hero.drinks.append(ActiveDrink.new(_skill("beber_azul").drink))
	_use(battle, "beber_vermelha")
	assert_eq(battle.turn, 3)
	assert_eq(battle.actions_left, 1, "sem ação sobrando, paga no turno seguinte")
	battle.act(BattleAction.defend())
	assert_eq(battle.actions_left, 2)


func test_poison_hurts_before_the_enemy_acts_and_can_win() -> void:
	var battle := _trained(_battle("anderson", [_enemy(9999.0, 0.001)]))
	_use(battle, "arremessar_verde")
	var events := battle.act(BattleAction.defend())
	var poison := _of(events, Type.CURSE_HURT)
	assert_eq(poison.size(), 1)
	assert_almost_eq(poison[0].amount, battle.hero.data.attack * _skill("arremessar_verde").curse.attack_ratio_per_turn, 0.01)
	battle.enemies[0].life = 1.0
	battle.act(BattleAction.defend())
	events = battle.act(BattleAction.defend())
	assert_eq(battle.outcome, Battle.Outcome.VICTORY)
	assert_eq(_damages(events, 0), [], "caiu antes de bater")


func test_black_ink_spends_every_color_on_everyone() -> void:
	var battle := _fused(_battle("anderson", [_enemy(9999.0, 0.001), _enemy(9999.0, 0.001)]))
	assert_eq(_damages(_use(battle, "tinta_preta"), BattleEvent.HERO).size(), 2)
	assert_lt(battle.hero.inks.max(), 2)
	battle.hero.inks = [2, 2, 0]
	assert_false(battle.is_valid(BattleAction.use_skill(_known(battle, "tinta_preta"))))


func test_pedro_always_has_a_full_hand_and_sees_the_next_card() -> void:
	var battle := _battle("pedro", [_enemy(99999.0, 0.001)])
	for action: int in 20:
		assert_eq(battle.hero.hand.cards.size(), 3)
		var next: CardData = battle.hero.hand.next()
		_play(battle, 0)
		assert_eq(battle.hero.hand.cards.back(), next, "a que ele viu é a que entrou")


func test_deck_keeps_nine_cards() -> void:
	var battle := _battle("pedro", [_enemy(99999.0, 0.001)])
	for action: int in 25:
		_play(battle, 0)
	var hand: CardHand = battle.hero.hand
	assert_eq(hand.cards.size() + hand._pile.size() + hand._discard.size(), 9)


func test_third_card_of_the_same_color_hits_twice_as_hard() -> void:
	var battle := _battle("pedro", [_enemy(99999.0, 0.001)])
	_give_cards(battle, [&"vermelha", &"vermelha", &"vermelha"])
	var first := _damages(_play(battle, 0), BattleEvent.HERO)
	_play(battle, 0)
	var third := _play(battle, 0)
	assert_eq(int(_of(third, Type.CARD_PLAYED)[0].amount), CardHand.Combo.ALL_SAME)
	assert_almost_eq(float(_damages(third, BattleEvent.HERO)[0]), float(first[0]) * 2.0, 0.02)
	assert_true(battle.hero.hand.sequence().is_empty(), "a combinação recomeça")


func test_three_colors_make_the_last_one_hit_everyone() -> void:
	var battle := _battle("pedro", [_enemy(9999.0, 0.001), _enemy(9999.0, 0.001)])
	_give_cards(battle, [&"azul", &"vermelha", &"amarela"])
	assert_eq(_damages(_play(battle, 0), BattleEvent.HERO).size(), 1)
	_play(battle, 0)
	var third := _play(battle, 0)
	assert_eq(_of(third, Type.CARD_PLAYED)[0].target, BattleEvent.ALL_ENEMIES)
	assert_eq(_damages(third, BattleEvent.HERO).size(), 2)
	assert_true(battle.enemies.all(func(enemy: BattleEnemy) -> bool: return enemy.has_curse(&"ofuscado")))


func test_blue_card_gives_magic_back() -> void:
	var battle := _battle("pedro", [_enemy(9999.0, 0.001)])
	battle.hero.magic = 5
	_give_cards(battle, [&"azul", &"vermelha", &"amarela"])
	_play(battle, 0)
	assert_eq(battle.hero.magic, 5 + _skill("carta_azul").magic_restored)


func test_sleeve_keeps_one_card_without_spending_an_action() -> void:
	var battle := _battle("pedro", [_enemy(9999.0, 0.001)])
	_give_cards(battle, [&"azul", &"vermelha", &"amarela"])
	battle.act(BattleAction.use_skill(_skill("carta_na_manga"), 0, 1))
	assert_eq(battle.actions_left, 2)
	assert_eq(battle.hero.hand.sleeve.id, &"vermelha")
	assert_eq(battle.hero.hand.cards.size(), 3)
	assert_true(battle.can_flee(), "ainda não gastou nada do turno")
	assert_false(battle.is_valid(BattleAction.use_skill(_skill("carta_na_manga"), 0, 0)), "só cabe uma")
	var events := _play(battle, CardHand.SLEEVE)
	assert_eq(_of(events, Type.CARD_PLAYED)[0].key, &"vermelha")
	assert_null(battle.hero.hand.sleeve)
	assert_false(battle.is_valid(BattleAction.use_skill(battle.hero.data.basic_attack, 0, CardHand.SLEEVE)))


func test_repetition_plays_the_last_card_again() -> void:
	var battle := _trained(_battle("pedro", [_enemy(9999.0, 0.001)]))
	var again := BattleAction.use_skill(_skill("mais_uma_repeticao"))
	assert_false(battle.is_valid(again), "nada foi jogado ainda")
	_give_cards(battle, [&"amarela", &"vermelha", &"azul"])
	_play(battle, 0)
	assert_eq(_of(battle.act(again), Type.CARD_PLAYED)[0].key, &"amarela")


func test_rain_plays_the_whole_hand_and_moves_on_when_the_target_falls() -> void:
	var battle := _fused(_battle("pedro", [_enemy(1.0, 0.001), _enemy(9999.0, 0.001)]))
	_give_cards(battle, [&"vermelha", &"vermelha", &"amarela"])
	var events := battle.act(BattleAction.use_skill(_known(battle, "chuva_de_cartas"), 0))
	var targets: Array = _of(events, Type.CARD_PLAYED).map(func(event: BattleEvent) -> int: return event.target)
	assert_eq(targets, [0, 1, 1])
	assert_eq(battle.actions_left, 1)
	assert_eq(battle.hero.hand.cards.size(), 3)
