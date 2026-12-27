extends GutTest
## O que é próprio da região 4: magia bebida, escudo, habilidade trancada e espelho.

const Type := BattleEvent.Type

var _potion: ItemData = load("res://data/items/pocao.tres")


func _move(id: StringName, power: float) -> EnemyMoveData:
	var move := EnemyMoveData.new()
	move.id = id
	move.power = power
	return move


func _enemy(moves: Array[EnemyMoveData], life: float = 5000.0) -> EnemyData:
	var enemy := EnemyData.new()
	enemy.life = life
	enemy.attack = 10.0
	enemy.defense = 10.0
	enemy.moves = moves
	return enemy


func _battle(enemies: Array[EnemyData], hero_id: String = "binga") -> Battle:
	var config: CombatConfig = (load("res://data/combat_config.tres") as CombatConfig).duplicate()
	config.min_variation = 1.0
	config.max_variation = 1.0
	var hero: HeroBattleData = (load("res://data/heroes/%s.tres" % hero_id) as HeroData).battle.duplicate()
	hero.skills = hero.skills + hero.later_skills
	return Battle.new(hero, {_potion: 3}, enemies, load("res://data/modes/aventura.tres"), config, RandomNumberGenerator.new())


func _skill(id: String) -> SkillData:
	return load("res://data/skills/%s.tres" % id)


func _use(battle: Battle, id: String, target: int = 0) -> Array[BattleEvent]:
	return battle.act(BattleAction.use_skill(_skill(id), target))


func _attack(battle: Battle, target: int = 0) -> Array[BattleEvent]:
	return battle.act(BattleAction.use_skill(battle.hero.data.basic_attack, target))


func _of(events: Array[BattleEvent], type: Type) -> Array:
	return events.filter(func(event: BattleEvent) -> bool: return event.type == type)


func _damage_to_hero(events: Array[BattleEvent]) -> float:
	return _of(events, Type.DAMAGE).filter(func(event: BattleEvent) -> bool: return event.target == BattleEvent.HERO)[0].amount


func _drain(amount: int) -> EnemyMoveData:
	var move := _move(&"sopro", 10.0)
	move.magic_drain = amount
	move.dry_multiplier = 2.0
	return move


func test_drain_takes_magic() -> void:
	var battle := _battle([_enemy([_drain(8)])])
	battle.start()
	var before: int = battle.hero.magic
	_attack(battle)
	var events := _attack(battle)
	assert_eq(battle.hero.magic, before - 8)
	assert_eq(_of(events, Type.MAGIC_DRAINED)[0].amount, 8.0)


func test_drain_hits_harder_when_magic_is_missing() -> void:
	var full := _battle([_enemy([_drain(8)])])
	full.start()
	_attack(full)
	var normal: float = _damage_to_hero(_attack(full))
	var empty := _battle([_enemy([_drain(8)])])
	empty.hero.magic = 3
	empty.start()
	_attack(empty)
	var events := _attack(empty)
	assert_almost_eq(_damage_to_hero(events), normal * 2.0, 0.01)
	assert_eq(empty.hero.magic, 0, "leva o que tinha")


func test_defending_keeps_the_magic() -> void:
	var battle := _battle([_enemy([_drain(8)])])
	battle.hero.magic = 3
	battle.start()
	battle.act(BattleAction.defend())
	var events := _attack(battle)
	assert_eq(battle.hero.magic, 3)
	assert_eq(_of(events, Type.MAGIC_DRAINED).size(), 0)


func test_cage_heals_with_the_stolen_magic() -> void:
	var cage := _drain(10)
	cage.heal_per_magic = 0.01
	var battle := _battle([_enemy([cage], 1000.0)])
	battle.enemies[0].life = 500.0
	battle.start()
	_attack(battle)
	assert_almost_eq((_of(_attack(battle), Type.ENEMY_HEALED)[0] as BattleEvent).amount, 100.0, 0.01)


func test_shield_halves_the_hits_on_the_others() -> void:
	var guard := _enemy([_move(&"golpe", 1.0)])
	guard.cover_multiplier = 0.5
	var battle := _battle([guard, _enemy([_move(&"golpe", 1.0)])])
	var covered := _of(battle.start(), Type.COVER_STARTED)
	assert_eq(covered.map(func(event: BattleEvent) -> int: return event.target), [1])
	var on_guard: float = _of(_attack(battle, 0), Type.DAMAGE)[0].amount
	var on_other: float = _of(_attack(battle, 1), Type.DAMAGE)[0].amount
	assert_almost_eq(on_other, on_guard * 0.5, 0.01)


func test_shield_falls_with_the_guard() -> void:
	var guard := _enemy([_move(&"golpe", 1.0)], 1.0)
	guard.cover_multiplier = 0.5
	var battle := _battle([guard, _enemy([_move(&"golpe", 1.0)])])
	battle.start()
	assert_true(battle.is_covered(1))
	assert_eq(_of(_attack(battle, 0), Type.COVER_ENDED).size(), 1)
	assert_false(battle.is_covered(1))


func _lock(turns: int) -> EnemyMoveData:
	var move := _move(&"indeferido", 1.0)
	move.lock_turns = turns
	return move


func test_lock_takes_the_last_skill_for_its_turns() -> void:
	var battle := _battle([_enemy([_lock(2), _move(&"golpe", 1.0), _move(&"golpe", 1.0)])])
	battle.start()
	_use(battle, "jato")
	var events := _attack(battle)
	assert_eq(_of(events, Type.SKILL_LOCKED).map(func(event: BattleEvent) -> StringName: return event.key), [&"jato"])
	for turn: int in 2:
		assert_false(battle.is_valid(BattleAction.use_skill(_skill("jato"))), "turno %d" % turn)
		assert_true(battle.is_valid(BattleAction.use_skill(battle.hero.data.basic_attack)))
		_attack(battle)
		_attack(battle)
	assert_true(battle.is_valid(BattleAction.use_skill(_skill("jato"))))


func test_lock_covers_every_way_of_using_the_skill() -> void:
	var battle := _battle([_enemy([_lock(2)])], "anderson")
	battle.start()
	_use(battle, "arremessar_vermelha")
	_attack(battle)
	assert_eq(battle.hero.locked_skill.id, &"formula_vermelha")
	assert_false(battle.is_valid(BattleAction.use_skill(_skill("beber_vermelha"))))


func test_basic_attack_is_never_locked() -> void:
	var battle := _battle([_enemy([_lock(2)])])
	battle.start()
	_attack(battle)
	assert_eq(_of(_attack(battle), Type.SKILL_LOCKED).size(), 0)
	assert_null(battle.hero.locked_skill)


func test_habeas_corpus_frees_the_locked_skill() -> void:
	var battle := _battle([_enemy([_lock(3)])], "mauricio")
	battle.start()
	_use(battle, "arremesso_de_processo")
	_attack(battle)
	assert_not_null(battle.hero.locked_skill)
	assert_eq(_of(_use(battle, "habeas_corpus"), Type.SKILL_UNLOCKED).size(), 1)
	assert_null(battle.hero.locked_skill)


func _mirror(ratio: float, limit: float) -> EnemyMoveData:
	var move := _move(&"espelho", 5.0)
	move.mirror_ratio = ratio
	move.mirror_limit = limit
	return move


## Dano que um golpe comum deste poder causa no mesmo herói.
func _plain_damage(power: float) -> float:
	var battle := _battle([_enemy([_move(&"golpe", power)])])
	battle.start()
	_attack(battle)
	return _damage_to_hero(_attack(battle))


func test_mirror_returns_the_last_skill() -> void:
	var battle := _battle([_enemy([_mirror(1.0, 500.0)])])
	battle.start()
	_use(battle, "jato")
	var events := _attack(battle)
	assert_eq(battle.hero.last_skill, battle.hero.data.basic_attack)
	var dealt: float = _of(events, Type.DAMAGE)[0].amount
	assert_almost_eq(_damage_to_hero(events), _plain_damage(dealt), 0.01)


func test_mirror_stays_between_its_floor_and_its_limit() -> void:
	var weak := _battle([_enemy([_mirror(1.0, 500.0)])])
	weak.start()
	_attack(weak)
	# Reabastecer não causa dano: é o jeito de enganar o espelho.
	assert_almost_eq(_damage_to_hero(_use(weak, "reabastecer")), _plain_damage(5.0), 0.01)
	var strong := _battle([_enemy([_mirror(100.0, 40.0)])])
	strong.start()
	_attack(strong)
	assert_almost_eq(_damage_to_hero(_attack(strong)), _plain_damage(40.0), 0.01)


func test_free_skills_do_not_fool_the_mirror() -> void:
	var battle := _battle([_enemy([_mirror(1.0, 500.0)])], "gustavo")
	battle.start()
	_attack(battle)
	var before: float = battle.hero.last_skill_damage
	_use(battle, "fiado")
	assert_eq(battle.hero.last_skill, battle.hero.data.basic_attack)
	assert_eq(battle.hero.last_skill_damage, before)


func test_every_hero_has_a_rival_with_a_mirror() -> void:
	for id: String in ["binga", "dodo", "daniel", "gustavo", "serginho", "rael", "mauricio", "anderson", "pedro"]:
		var rival: EnemyData = load("res://data/enemies/rival_%s.tres" % id)
		assert_true(rival.is_boss, id)
		for phase: EnemyPhaseData in rival.phases:
			assert_true(phase.moves.any(func(move: EnemyMoveData) -> bool: return move.mirror_ratio > 0.0), id)
