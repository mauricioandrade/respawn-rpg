class_name Battle
extends RefCounted
## Batalha por turnos de um herói contra 1 a 3 inimigos.
## Cada chamada devolve os eventos do que aconteceu, na ordem.

enum Outcome { ONGOING, VICTORY, DEFEAT, FLED }

const MAX_ENEMIES: int = 3

var hero: BattleHero
var enemies: Array[BattleEnemy] = []
var items: Dictionary[ItemData, int]
var turn: int = 0
var actions_left: int = 0
var outcome: Outcome = Outcome.ONGOING

var _mode: ModeData
var _config: CombatConfig
var _calculator: DamageCalculator
var _rng: RandomNumberGenerator
var _events: Array[BattleEvent] = []


## is_retry vale para a nova tentativa depois de uma derrota, que em alguns modos dá mais vida.
func _init(
	hero_data: HeroBattleData,
	carried_items: Dictionary[ItemData, int],
	enemy_list: Array[EnemyData],
	mode: ModeData,
	config: CombatConfig,
	rng: RandomNumberGenerator,
	is_retry: bool = false
) -> void:
	assert(enemy_list.size() >= 1 and enemy_list.size() <= MAX_ENEMIES, "São de 1 a 3 inimigos.")
	hero = BattleHero.new(hero_data, 1.0 + mode.retry_life_bonus if is_retry else 1.0)
	items = carried_items.duplicate()
	for enemy_data: EnemyData in enemy_list:
		enemies.append(BattleEnemy.new(enemy_data, mode.enemy_life_multiplier))
	_mode = mode
	_config = config
	_rng = rng
	_calculator = DamageCalculator.new(config, rng)


func start() -> Array[BattleEvent]:
	assert(turn == 0, "A batalha já começou.")
	if hero.data.aim != null:
		hero.roll_aim(_rng)
		_announce_aim()
	_announce_intents()
	_begin_turn()
	return _take_events()


## Faz uma ação do herói. Na última do turno, espíritos e inimigos agem em seguida.
func act(action: BattleAction) -> Array[BattleEvent]:
	if not is_valid(action):
		push_error("Ação inválida na batalha.")
		return []
	actions_left -= 1
	match action.kind:
		BattleAction.Kind.SKILL:
			_use_skill(action.skill, action.target)
		BattleAction.Kind.ITEM:
			_use_item(action.item)
		BattleAction.Kind.DEFEND:
			hero.is_defending = true
			_emit(BattleEvent.Type.DEFENDED)
			if hero.data.gauge != null:
				_change_gauge(hero.data.gauge.change_when_defending)
		BattleAction.Kind.FLEE:
			_flee()
	if outcome == Outcome.ONGOING and actions_left == 0:
		_finish_turn()
	return _take_events()


func is_valid(action: BattleAction) -> bool:
	if outcome != Outcome.ONGOING or actions_left <= 0:
		return false
	match action.kind:
		BattleAction.Kind.SKILL:
			return _can_use(action.skill) and _is_target_valid(action.skill, action.target)
		BattleAction.Kind.ITEM:
			return items.get(action.item, 0) > 0
		BattleAction.Kind.FLEE:
			return can_flee()
	return true


## Fugir gasta o turno todo, então só vale antes da primeira ação.
func can_flee() -> bool:
	if actions_left < _config.actions_per_turn:
		return false
	return not enemies.any(func(enemy: BattleEnemy) -> bool: return enemy.data.is_boss)


## Todas as ações possíveis agora, menos fugir.
func valid_actions() -> Array[BattleAction]:
	var candidates: Array[BattleAction] = [BattleAction.defend()]
	for item: ItemData in items:
		candidates.append(BattleAction.use_item(item))
	var skills: Array[SkillData] = [hero.data.basic_attack]
	skills.append_array(hero.data.skills)
	for skill: SkillData in skills:
		if skill.needs_target():
			for i: int in enemies.size():
				candidates.append(BattleAction.use_skill(skill, i))
		else:
			candidates.append(BattleAction.use_skill(skill))
	return candidates.filter(is_valid)


## Quem a flecha torta acerta: o próximo de pé depois do alvo ou, sozinho, ele mesmo.
func ricochet_target(target: int) -> int:
	for step: int in range(1, enemies.size()):
		var other: int = (target + step) % enemies.size()
		if enemies[other].is_alive():
			return other
	return target


func _can_use(skill: SkillData) -> bool:
	var is_known: bool = skill == hero.data.basic_attack or skill in hero.data.skills
	return is_known and hero.can_pay(skill) and hero.has_room_for(skill.summon)


func _is_target(index: int) -> bool:
	return index >= 0 and index < enemies.size() and enemies[index].is_alive()


func _is_target_valid(skill: SkillData, index: int) -> bool:
	if not skill.needs_target():
		return true
	if not _is_target(index):
		return false
	return skill.intent_effect == SkillData.IntentEffect.NONE or enemies[index].can_be_blocked()


func _begin_turn() -> void:
	turn += 1
	hero.is_defending = false
	hero.evasion = 0.0
	hero.exposure = 0.0
	_emit(BattleEvent.Type.TURN_STARTED, BattleEvent.HERO, BattleEvent.HERO, turn)
	if hero.loses_next_turn:
		hero.loses_next_turn = false
		actions_left = 0
		_emit(BattleEvent.Type.TURN_LOST)
		_finish_turn()
	else:
		actions_left = _config.actions_per_turn


func _finish_turn() -> void:
	_summons_attack()
	if outcome != Outcome.ONGOING:
		return
	_marks_hurt()
	if outcome != Outcome.ONGOING:
		return
	_enemies_attack()
	if outcome != Outcome.ONGOING:
		return
	for i: int in enemies.size():
		if not enemies[i].is_alive():
			continue
		if enemies[i].regrow_shell():
			_emit(BattleEvent.Type.SHELL_RESTORED, BattleEvent.HERO, i)
		for curse: ActiveCurse in enemies[i].age_curses():
			_emit(BattleEvent.Type.CURSE_ENDED, BattleEvent.HERO, i, 0.0, curse.data.status)
	_announce_intents()
	_begin_turn()


func _use_skill(skill: SkillData, target: int) -> void:
	var targets: Array[int] = _targets_of(skill, target)
	var is_crooked: bool = skill.follows_aim and hero.aim() == BattleHero.Aim.CROOKED
	var multiplier: float = hero.shot_multiplier if skill.follows_aim else 1.0
	var gauge_before: int = hero.gauge
	var gauge_spent: int = hero.gauge if skill.empties_gauge else skill.gauge_cost
	_emit(BattleEvent.Type.ACTION, BattleEvent.HERO, _target_mark(skill, target), float(is_crooked), skill.id)
	_change_magic(skill.magic_restored - skill.magic_cost)
	_change_gauge(-hero.gauge if skill.empties_gauge else skill.gauge_gain - skill.gauge_cost)
	if skill.summon != null:
		hero.summons.append(ActiveSummon.new(skill.summon))
		_emit(BattleEvent.Type.SUMMONED)
	if skill.evasion > 0.0:
		hero.evasion = skill.evasion + skill.evasion_per_gauge * hero.gauge
	hero.exposure = maxf(hero.exposure, skill.exposure)
	if is_crooked:
		var hit: int = ricochet_target(target)
		multiplier *= hero.data.aim.same_target_multiplier if hit == target else hero.data.aim.ricochet_multiplier
		targets = [hit]
		_emit(BattleEvent.Type.RICOCHET, BattleEvent.HERO, hit)
	for index: int in targets:
		_strike(skill, index, multiplier, skill.power_per_gauge * gauge_spent)
		if enemies[index].is_alive():
			_change_marks(index, skill.marks + floori(skill.marks_per_gauge * gauge_before))
		if outcome != Outcome.ONGOING:
			return
	if skill.follows_aim:
		hero.spend_shot(_rng)
		_announce_aim()
	elif skill.steady_shots > 0:
		hero.steady(skill)
		_announce_aim()
	_charge_full_gauge()


func _announce_aim() -> void:
	_emit(BattleEvent.Type.AIM_CHANGED, BattleEvent.HERO, BattleEvent.HERO, hero.aim())


# A barra cheia cobra em vida, mas deixa o herói de pé: morto não paga.
func _charge_full_gauge() -> void:
	var gauge: GaugeData = hero.data.gauge
	if gauge == null or gauge.life_charged_when_full <= 0.0 or hero.gauge < gauge.maximum:
		return
	var charged: float = minf(hero.max_life * gauge.life_charged_when_full, maxf(0.0, hero.life - 1.0))
	hero.take_damage(charged)
	_emit(BattleEvent.Type.LIFE_CHARGED, BattleEvent.HERO, BattleEvent.HERO, charged)
	_change_gauge(gauge.value_after_charge - hero.gauge)


func _targets_of(skill: SkillData, target: int) -> Array[int]:
	var targets: Array[int] = []
	match skill.scope:
		SkillData.Scope.ENEMY:
			targets.append(target)
		SkillData.Scope.ALL_ENEMIES:
			for i: int in enemies.size():
				if enemies[i].is_alive():
					targets.append(i)
	return targets


func _target_mark(skill: SkillData, target: int) -> int:
	match skill.scope:
		SkillData.Scope.ENEMY:
			return target
		SkillData.Scope.ALL_ENEMIES:
			return BattleEvent.ALL_ENEMIES
	return BattleEvent.HERO


func _strike(skill: SkillData, target: int, multiplier: float, extra_power: float) -> void:
	var enemy: BattleEnemy = enemies[target]
	var power: float = skill.power + skill.missing_life_power * enemy.missing_life_ratio() + extra_power
	power += skill.power_per_mark * enemy.marks
	if skill.spends_marks:
		_change_marks(target, -enemy.marks)
	var element: float = 1.0
	if skill.consumed_status != &"" and skill.consumed_status in enemy.statuses:
		element = skill.consumed_multiplier
		enemy.statuses.erase(skill.consumed_status)
		_emit(BattleEvent.Type.STATUS_REMOVED, BattleEvent.HERO, target, 0.0, skill.consumed_status)
		if enemy.break_shell(skill.consumed_status):
			_emit(BattleEvent.Type.SHELL_BROKEN, BattleEvent.HERO, target)
	if power > 0.0:
		for hit: int in skill.hits:
			if enemy.is_alive():
				_damage_enemy(target, power * multiplier, element)
	if not enemy.is_alive():
		return
	_block_intent(target, skill.intent_effect)
	if skill.curse != null and enemy.add_curse(skill.curse):
		_emit(BattleEvent.Type.STATUS_ADDED, BattleEvent.HERO, target, 0.0, skill.curse.status)
	if skill.applied_status != &"" and skill.applied_status not in enemy.statuses:
		enemy.statuses.append(skill.applied_status)
		_emit(BattleEvent.Type.STATUS_ADDED, BattleEvent.HERO, target, 0.0, skill.applied_status)


func _damage_enemy(target: int, power: float, element: float = 1.0) -> void:
	var damage: float = _calculator.calculate(power, hero.data.attack, enemies[target].defense(), element)
	_hurt_enemy(target, damage, BattleEvent.Type.DAMAGE)


func _hurt_enemy(target: int, damage: float, type: BattleEvent.Type, key: StringName = &"") -> void:
	var enemy: BattleEnemy = enemies[target]
	enemy.take_damage(damage)
	_emit(type, BattleEvent.HERO, target, damage, key)
	if not enemy.is_alive():
		_emit(BattleEvent.Type.DEATH, BattleEvent.HERO, target)
		if _first_alive() < 0:
			_finish(Outcome.VICTORY)


func _use_item(item: ItemData) -> void:
	items[item] -= 1
	_emit(BattleEvent.Type.ACTION, BattleEvent.HERO, BattleEvent.HERO, 0.0, item.id)
	_emit(BattleEvent.Type.HEAL, BattleEvent.HERO, BattleEvent.HERO, hero.heal(hero.max_life * item.life_ratio))


# Os inimigos ainda agem antes de o herói escapar.
func _flee() -> void:
	actions_left = 0
	_enemies_attack()
	if outcome == Outcome.ONGOING:
		_finish(Outcome.FLED)


func _summons_attack() -> void:
	for i: int in hero.summons.size():
		var summon: SummonData = hero.summons[i].data
		var target: int = _first_alive()
		_emit(BattleEvent.Type.SUMMON_ATTACK, BattleEvent.HERO, target, i)
		_damage_enemy(target, summon.power * (1.0 + summon.full_gauge_bonus * hero.gauge_ratio()))
		if outcome != Outcome.ONGOING:
			return
		_block_intent(target, summon.intent_effect)
	# O tempo passa antes do golpe dos inimigos: quem acabou de sair não absorve dano.
	for i: int in range(hero.summons.size() - 1, -1, -1):
		hero.summons[i].turns_left -= 1
		if hero.summons[i].turns_left == 0:
			hero.summons.remove_at(i)
			_emit(BattleEvent.Type.SUMMON_ENDED, BattleEvent.HERO, BattleEvent.HERO, i)


# Antes do golpe dos inimigos: quem cai pelas marcas já não bate.
func _marks_hurt() -> void:
	var marks: MarkData = hero.data.marks
	if marks == null:
		return
	for i: int in enemies.size():
		var enemy: BattleEnemy = enemies[i]
		if not enemy.is_alive() or enemy.marks == 0:
			continue
		if marks.attack_ratio_per_mark > 0.0:
			_hurt_enemy(i, hero.data.attack * marks.attack_ratio_per_mark * enemy.marks, BattleEvent.Type.MARKS_HURT)
			if outcome != Outcome.ONGOING:
				return
		if enemy.is_alive():
			_change_marks(i, -marks.lost_per_turn)


func _change_marks(target: int, difference: int) -> void:
	if hero.data.marks == null:
		return
	var enemy: BattleEnemy = enemies[target]
	var value: int = clampi(enemy.marks + difference, 0, hero.data.marks.maximum)
	if value != enemy.marks:
		enemy.marks = value
		_emit(BattleEvent.Type.MARKS_CHANGED, BattleEvent.HERO, target, value)


func _block_intent(target: int, effect: SkillData.IntentEffect) -> void:
	var enemy: BattleEnemy = enemies[target]
	if effect != SkillData.IntentEffect.NONE and enemy.is_alive() and enemy.can_be_blocked():
		enemy.blocked = effect
		_emit(BattleEvent.Type.INTENT_BLOCKED, BattleEvent.HERO, target, 0.0, enemy.intent().id)


func _enemies_attack() -> void:
	for i: int in enemies.size():
		if not enemies[i].is_alive():
			continue
		var has_struck: bool = _enemy_attacks(i)
		if not hero.is_alive():
			_emit(BattleEvent.Type.DEATH, i)
			_finish(Outcome.DEFEAT)
			return
		if has_struck:
			_end_hit_curses(i)
		if outcome != Outcome.ONGOING:
			return


# Devolve false se ele perdeu a vez.
func _enemy_attacks(index: int) -> bool:
	var enemy: BattleEnemy = enemies[index]
	if enemy.blocked != SkillData.IntentEffect.NONE:
		enemy.skip_turn()
		_emit(BattleEvent.Type.TURN_SKIPPED, index, index)
		return false
	var move: EnemyMoveData = enemy.intent()
	enemy.advance_intent()
	_hit_hero(index, move)
	if hero.is_alive():
		_charge_gauge_when_hit()
	for i: int in extra_hits(enemy):
		if hero.is_alive():
			_hit_hero(index, enemy.data.extra_move)
	return true


# Quem bateu mesmo amaldiçoado paga por isso. Quem perdeu a vez continua amaldiçoado.
func _end_hit_curses(index: int) -> void:
	for curse: ActiveCurse in enemies[index].take_hit_curses():
		_emit(BattleEvent.Type.CURSE_ENDED, BattleEvent.HERO, index, 0.0, curse.data.status)
		if curse.data.punish_power > 0.0:
			var damage: float = _calculator.calculate(
				curse.data.punish_power, hero.data.attack, enemies[index].defense()
			)
			_hurt_enemy(index, damage, BattleEvent.Type.PUNISHED, curse.data.status)
			if not enemies[index].is_alive():
				return
		_change_marks(index, curse.data.punish_marks)


## Quantas vezes este inimigo bate a mais neste modo.
func extra_hits(enemy: BattleEnemy) -> int:
	return _mode.extra_boss_hits if enemy.data.is_boss and enemy.data.extra_move != null else 0


func _hit_hero(index: int, move: EnemyMoveData) -> void:
	var protection: float = hero.summon_protection()
	# Defender e se esconder não somam: vale o que proteger mais.
	var shelter: float = _config.defend_multiplier if hero.is_defending else 1.0
	protection *= minf(shelter, 1.0 - hero.evasion) * (1.0 + hero.exposure) * enemies[index].hit_multiplier()
	var damage: float = _calculator.calculate(
		move.power, enemies[index].data.attack, hero.data.defense, 1.0, _mode.enemy_damage_multiplier, protection
	)
	hero.take_damage(damage)
	_emit(BattleEvent.Type.ACTION, index, BattleEvent.HERO, 0.0, move.id)
	_emit(BattleEvent.Type.DAMAGE, index, BattleEvent.HERO, damage)


func _charge_gauge_when_hit() -> void:
	var gauge: GaugeData = hero.data.gauge
	if gauge == null:
		return
	_change_gauge(gauge.gain_when_hit + (gauge.gain_when_hit_defending if hero.is_defending else 0))
	if gauge.loses_turn_when_full and hero.gauge >= gauge.maximum:
		hero.loses_next_turn = true
		_change_gauge(gauge.value_after_lost_turn - hero.gauge)


func _change_magic(difference: int) -> void:
	var value: int = clampi(hero.magic + difference, 0, hero.data.magic)
	if value != hero.magic:
		hero.magic = value
		_emit(BattleEvent.Type.MAGIC_CHANGED, BattleEvent.HERO, BattleEvent.HERO, value)


func _change_gauge(difference: int) -> void:
	if hero.data.gauge == null:
		return
	var value: int = clampi(hero.gauge + difference, 0, hero.data.gauge.maximum)
	if value != hero.gauge:
		hero.gauge = value
		_emit(BattleEvent.Type.GAUGE_CHANGED, BattleEvent.HERO, BattleEvent.HERO, value)


func _announce_intents() -> void:
	for i: int in enemies.size():
		if enemies[i].is_alive():
			_emit(BattleEvent.Type.INTENT, i, BattleEvent.HERO, 0.0, enemies[i].intent().id)


func _first_alive() -> int:
	for i: int in enemies.size():
		if enemies[i].is_alive():
			return i
	return -1


func _finish(result: Outcome) -> void:
	outcome = result
	actions_left = 0
	_emit(BattleEvent.Type.FINISHED, BattleEvent.HERO, BattleEvent.HERO, result)


func _emit(
	type: BattleEvent.Type,
	source: int = BattleEvent.HERO,
	target: int = BattleEvent.HERO,
	amount: float = 0.0,
	key: StringName = &""
) -> void:
	_events.append(BattleEvent.new(type, source, target, amount, key))


func _take_events() -> Array[BattleEvent]:
	var taken: Array[BattleEvent] = _events
	_events = []
	return taken
