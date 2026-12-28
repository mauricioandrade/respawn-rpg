extends GutTest
## Os inimigos do castelo juntam o que as outras regiões ensinaram.

const Type := BattleEvent.Type

var _potion: ItemData = load("res://data/items/pocao.tres")


func _enemy(id: String) -> EnemyData:
	return load("res://data/enemies/%s.tres" % id)


func _battle(ids: Array[String], hero_id: String = "binga") -> Battle:
	var config: CombatConfig = (load("res://data/combat_config.tres") as CombatConfig).duplicate()
	config.min_variation = 1.0
	config.max_variation = 1.0
	var enemies: Array[EnemyData] = []
	for id: String in ids:
		# Vida de sobra, para ninguém cair no meio do teste.
		var enemy: EnemyData = _enemy(id).duplicate()
		enemy.life = 9999.0
		enemies.append(enemy)
	var hero: HeroBattleData = (load("res://data/heroes/%s.tres" % hero_id) as HeroData).battle.duplicate()
	hero.life = 9999.0
	hero.skills = hero.skills + hero.later_skills
	return Battle.new(hero, {_potion: 3}, enemies, load("res://data/modes/aventura.tres"), config, RandomNumberGenerator.new())


func _pass_turn(battle: Battle) -> Array[BattleEvent]:
	battle.act(BattleAction.defend())
	return battle.act(BattleAction.use_skill(battle.hero.data.basic_attack))


func _has(events: Array[BattleEvent], type: Type) -> bool:
	return events.any(func(event: BattleEvent) -> bool: return event.type == type)


func test_intern_spills_and_skull_lights_it() -> void:
	var battle := _battle(["estagiario_do_inferno", "caveira_de_plantao"])
	battle.start()
	_pass_turn(battle)
	assert_true(battle.ground.has_oil(), "café no chão")
	_pass_turn(battle)
	assert_true(battle.ground.is_burning(), "o Fogo do Plantão acende")


func test_intern_cheers_the_others() -> void:
	var battle := _battle(["cobrador_de_metas", "estagiario_do_inferno"])
	battle.start()
	for turn: int in 3:
		_pass_turn(battle)
	assert_gt(battle.enemies[0].rally_multiplier, 1.0)


func test_minotaur_covers_the_others() -> void:
	var battle := _battle(["minotauro_da_seguranca", "caveira_de_plantao"])
	battle.start()
	assert_true(battle.is_covered(1))
	assert_false(battle.is_covered(0))


func test_collector_hits_harder_each_time() -> void:
	for move: EnemyMoveData in _enemy("cobrador_de_metas").moves:
		assert_gt(move.power_per_use, 0.0, move.display_name)


func test_coffee_and_fire_break_the_manager_suit() -> void:
	var battle := _battle(["gerente_de_garras"])
	battle.start()
	_pass_turn(battle)
	assert_true(battle.ground.has_oil())
	var whole: float = battle.enemies[0].defense()
	battle.act(BattleAction.light())
	assert_gt(battle.enemies[0].broken_turns_left, 0)
	assert_lt(battle.enemies[0].defense(), whole)


func test_manager_locks_the_last_skill() -> void:
	var battle := _battle(["gerente_de_garras"], "mauricio")
	battle.start()
	_pass_turn(battle)
	_pass_turn(battle)
	# Terceiro golpe: a Advertência. A última habilidade usada fica trancada.
	assert_eq(battle.enemies[0].intent().id, &"advertencia")
	var skill: SkillData = load("res://data/skills/arremesso_de_processo.tres")
	battle.act(BattleAction.use_skill(skill))
	var events := battle.act(BattleAction.use_skill(battle.hero.data.basic_attack))
	assert_true(_has(events, Type.SKILL_LOCKED))
	assert_eq(battle.hero.locked_skill, skill)
