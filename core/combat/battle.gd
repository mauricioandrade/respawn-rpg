class_name Battle
extends RefCounted
## Batalha por turnos de um herói contra 1 a 3 inimigos.
## Cada chamada devolve os eventos do que aconteceu, na ordem.
## Com waits_for_press, para em cada golpe até resume() dizer se o botão foi apertado na hora.

signal _pressed

enum Outcome { ONGOING, VICTORY, DEFEAT, FLED }

const MAX_ENEMIES: int = 3

var hero: BattleHero
var enemies: Array[BattleEnemy] = []
var items: Dictionary[ItemData, int]
var turn: int = 0
var actions_left: int = 0
var ground: BattleFloor
var outcome: Outcome = Outcome.ONGOING
## Moedas que o herói leva no bolso, e as que já perdeu nesta luta.
var purse: int = 0
var stolen_coins: int = 0
var items_used: int = 0
## Inimigos derrubados pelo fogo do chão.
var burned_down: int = 0
## A peça que levantou o herói nesta luta, e que por isso acabou. null: nenhuma.
var spent_gear: GearData
## Desligado, ninguém precisa chamar resume(), e todo golpe sai como sem o aperto.
var waits_for_press: bool = false
## O último evento devolvido é o golpe que espera o aperto.
var is_waiting: bool = false

var _mode: ModeData
var _config: CombatConfig
var _calculator: DamageCalculator
var _rng: RandomNumberGenerator
var _events: Array[BattleEvent] = []
# Ainda não fez nada neste turno.
var _is_turn_fresh: bool = false
# Dano que a habilidade em andamento já causou.
var _dealt: float = 0.0
# Quanto do golpe em andamento sai, por causa dos males do herói.
var _strength: float = 1.0
# O que o aperto na hora certa muda no golpe em andamento.
var _press_attack: float = 1.0
var _press_defense: float = 1.0
## A vida que o aperto poupou no golpe. O que o herói devolve conta com ela, para acertar nunca atrapalhar.
var _press_saved: float = 0.0
var _is_on_time: bool = false
# Um aperto por ação, mesmo que ela jogue várias cartas.
var _has_asked: bool = false
# Neste turno alguém bate mais forte em quem tem a barra alta: a cobrança dela espera.
var _is_charge_held: bool = false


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
	ground = BattleFloor.new(config.ground.burn_turns)
	_rng = rng
	_calculator = DamageCalculator.new(config, rng)
	if hero_data.deck != null:
		hero.hand = CardHand.new(hero_data.deck, rng)


func start() -> Array[BattleEvent]:
	assert(turn == 0, "A batalha já começou.")
	if hero.has_free_magic:
		_emit(BattleEvent.Type.BOOST_ADDED, BattleEvent.HERO, BattleEvent.HERO, 0.0, hero.keepsake.first_magic_status)
	_change_gauge(hero.weapon.starting_gauge)
	if hero.data.aim != null:
		hero.roll_aim(_rng)
		_announce_aim()
	if hero.hand != null:
		_emit(BattleEvent.Type.HAND_CHANGED)
	for i: int in enemies.size():
		_change_marks(i, hero.weapon.starting_marks)
		if not enemies[i].data.phases.is_empty():
			_emit(BattleEvent.Type.PHASE_STARTED, i)
		if is_covered(i):
			_emit(BattleEvent.Type.COVER_STARTED, BattleEvent.HERO, i)
	_announce_intents()
	_begin_turn()
	return _take_events()


## Faz uma ação do herói. Na última do turno, espíritos e inimigos agem em seguida.
func act(action: BattleAction) -> Array[BattleEvent]:
	if is_waiting or not is_valid(action):
		push_error("Ação inválida na batalha.")
		return []
	_perform(action)
	return _take_events()


## Continua do golpe em que parou.
func resume(is_on_time: bool) -> Array[BattleEvent]:
	if not is_waiting:
		push_error("Nenhum golpe espera o botão.")
		return []
	is_waiting = false
	_is_on_time = is_on_time
	_pressed.emit()
	return _take_events()


func _perform(action: BattleAction) -> void:
	_has_asked = false
	_press_attack = 1.0
	if action.skill == null or not hero.is_free(action.skill):
		actions_left -= 1
		_is_turn_fresh = false
	match action.kind:
		BattleAction.Kind.SKILL:
			_dealt = 0.0
			hero.spend_free_use(action.skill)
			await _use_skill(action.skill, action.target, action.card)
			_remember(action.skill)
			if _dealt > 0.0:
				_end_ailments(hero.take_hit_ailments())
		BattleAction.Kind.ITEM:
			_use_item(action.item, action.target)
		BattleAction.Kind.DEFEND:
			var is_first_defense: bool = not hero.is_defending
			hero.is_defending = true
			_emit(BattleEvent.Type.DEFENDED)
			if hero.data.gauge != null:
				if is_first_defense:
					hero.prepaid_gauge = hero.gauge_in_advance()
				_change_gauge(hero.data.gauge.change_when_defending + (hero.prepaid_gauge if is_first_defense else 0))
		BattleAction.Kind.LIGHT:
			_emit(BattleEvent.Type.FLOOR_LIT)
			_change_floor(FloorData.Effect.LIGHT)
		BattleAction.Kind.FLEE:
			await _flee()
	if outcome == Outcome.ONGOING and actions_left == 0:
		await _finish_turn()


# Logo depois do evento do golpe, porque é na animação dele que o botão vale.
func _ask_press(bonus: float) -> float:
	if not waits_for_press:
		return 1.0
	is_waiting = true
	await _pressed
	return bonus if _is_on_time else 1.0


# skill: a que dá o dano. Quem está sem força nenhuma não tem o que melhorar.
func _ask_attack_press(skill: SkillData, extra_power: float = 0.0) -> void:
	if _has_asked or _strength <= 0.0 or not _deals_damage(skill, extra_power):
		return
	_has_asked = true
	_press_attack = await _ask_press(_config.on_time_attack)


func is_valid(action: BattleAction) -> bool:
	if outcome != Outcome.ONGOING or actions_left <= 0:
		return false
	if is_banned(action):
		return false
	match action.kind:
		BattleAction.Kind.SKILL:
			return (
				_can_use(action.skill)
				and _is_target_valid(action.skill, action.target)
				and _is_card_valid(action.skill, action.card)
			)
		BattleAction.Kind.ITEM:
			return items.get(action.item, 0) > 0 and _would_item_help(action.item, action.target)
		BattleAction.Kind.FLEE:
			return can_flee()
		BattleAction.Kind.LIGHT:
			return ground.has_oil()
	return true


## Um chefe de pé pode proibir um tipo de ação. O ataque básico escapa sempre.
func is_banned(action: BattleAction) -> bool:
	match action.kind:
		BattleAction.Kind.SKILL:
			if hero.locked_skill != null and hero.taught_skill(action.skill) == hero.locked_skill:
				return true
			return action.skill != hero.data.basic_attack and has_ban(EnemyPhaseData.Ban.SKILLS)
		BattleAction.Kind.ITEM:
			return has_ban(EnemyPhaseData.Ban.ITEM)
		BattleAction.Kind.DEFEND:
			return has_ban(EnemyPhaseData.Ban.DEFEND)
	return false


func has_ban(ban: EnemyPhaseData.Ban) -> bool:
	return enemies.any(func(enemy: BattleEnemy) -> bool: return enemy.is_alive() and enemy.ban() == ban)


## Tem outro inimigo de pé segurando o escudo na frente dele?
func is_covered(index: int) -> bool:
	return cover_of(index) < 1.0


## Quanto do golpe do herói passa. Quem segura escudo não se esconde atrás de outro.
func cover_of(index: int) -> float:
	var passes: float = enemies[index].data.cover_multiplier
	if passes < 1.0 or not enemies[index].is_alive():
		return 1.0
	for enemy: BattleEnemy in enemies:
		if enemy.is_alive():
			passes = minf(passes, enemy.data.cover_multiplier)
	return passes


## Fugir gasta o turno todo, então só vale antes da primeira ação.
func can_flee() -> bool:
	if not _is_turn_fresh:
		return false
	return not enemies.any(func(enemy: BattleEnemy) -> bool: return enemy.data.is_boss)


## Todas as ações possíveis agora, menos fugir.
func valid_actions() -> Array[BattleAction]:
	var candidates: Array[BattleAction] = [BattleAction.defend(), BattleAction.light()]
	for item: ItemData in items:
		for target: int in (range(enemies.size()) if item.needs_target() else [0]):
			candidates.append(BattleAction.use_item(item, target))
	for skill: SkillData in _usable_skills():
		var targets: Array = range(enemies.size()) if skill.needs_target() else [0]
		var cards: Array = [0]
		if skill.needs_card():
			cards = range(CardHand.SLEEVE, hero.hand.cards.size())
		for target: int in targets:
			for card: int in cards:
				candidates.append(BattleAction.use_skill(skill, target, card))
	return candidates.filter(is_valid)


## Quem a flecha torta acerta: o próximo de pé depois do alvo ou, sozinho, ele mesmo.
func ricochet_target(target: int) -> int:
	for step: int in range(1, enemies.size()):
		var other: int = (target + step) % enemies.size()
		if can_reach(other):
			return other
	return target


func _can_use(skill: SkillData) -> bool:
	if skill.is_once_per_battle and skill.id in hero.spent_skills:
		return false
	return skill in _usable_skills() and hero.can_pay(skill) and hero.has_room_for(skill.summon) and _would_help(skill)


# Vantagem que ele já tem não acumula. Sem espírito em campo não há quem mandar, e sem nada bebido não há o que tirar.
func _would_help(skill: SkillData) -> bool:
	if skill.makes_next_free and hero.credit != null:
		return false
	if skill.next_card_multiplier > 1.0 and hero.charge != null:
		return false
	if skill.flushes_drinks() and hero.drinks.is_empty():
		return false
	if skill.heal_per_gauge > 0.0 and hero.gauge == 0:
		return false
	var needs_summon: bool = skill.takes_summon or skill.summon_strength > 0.0 and skill.summon == null
	return not needs_summon or not hero.summons.is_empty()


# O ataque básico e as que ele leva. Quem tem jeitos de usar entra com eles no lugar.
func _usable_skills() -> Array[SkillData]:
	var skills: Array[SkillData] = [hero.data.basic_attack]
	for skill: SkillData in hero.data.skills:
		if skill.variants.is_empty():
			skills.append(skill)
		else:
			skills.append_array(skill.variants)
	return skills


# Os que só curam a vida saem sempre, como a poção.
func _would_item_help(item: ItemData, target: int) -> bool:
	if item.needs_target():
		return can_reach(target)
	if item.life_ratio > 0.0:
		return true
	var clears: bool = item.clears_ailments and (not hero.ailments.is_empty() or hero.locked_skill != null)
	return clears or item.magic_ratio > 0.0 and hero.magic < hero.data.magic


func _is_card_valid(skill: SkillData, index: int) -> bool:
	if skill.next_card != null:
		return hero.hand.can_mark(skill.next_card)
	if skill.gathered_card != null:
		return hero.hand.can_gather(skill.gathered_card)
	match skill.card_use:
		SkillData.CardUse.PLAY, SkillData.CardUse.PLAY_NEXT:
			return hero.hand.has(index)
		SkillData.CardUse.PLAY_WITH_SLEEVE:
			return hero.hand.sleeve != null and index != CardHand.SLEEVE and hero.hand.has(index)
		SkillData.CardUse.KEEP:
			return hero.hand.sleeve == null and index != CardHand.SLEEVE and hero.hand.has(index)
		SkillData.CardUse.REPEAT:
			return hero.hand.last_played != null
	return true


## Quem está mergulhado no óleo fica fora de alcance.
func can_reach(index: int) -> bool:
	return index >= 0 and index < enemies.size() and enemies[index].is_alive() and not enemies[index].is_submerged


# O fogo tira do óleo quem está no fundo, então a habilidade que acende alcança todos.
func _will_reach(skill: SkillData, index: int) -> bool:
	if can_reach(index):
		return true
	var lights_up: bool = skill.floor_effect == FloorData.Effect.LIGHT and ground.has_oil()
	return lights_up and index >= 0 and index < enemies.size() and enemies[index].is_alive()


func _has_required_status(skill: SkillData, index: int) -> bool:
	return skill.required_status == &"" or skill.required_status in enemies[index].statuses


# A que explode não troca a que já está queimando.
func _accepts_curse(skill: SkillData, index: int) -> bool:
	return skill.curse == null or skill.curse.burst_power <= 0.0 or not enemies[index].has_curse(skill.curse.status)


func _is_target_valid(skill: SkillData, index: int) -> bool:
	if skill.scope == SkillData.Scope.ALL_ENEMIES:
		return range(enemies.size()).any(func(i: int) -> bool: return _will_reach(skill, i) and _has_required_status(skill, i) and _accepts_curse(skill, i))
	if not skill.needs_target():
		return true
	if not _will_reach(skill, index) or enemies[index].marks < skill.marks_needed:
		return false
	if not _accepts_curse(skill, index):
		return false
	if skill.intent_effect == SkillData.IntentEffect.NONE:
		return true
	if skill.spares_spells and enemies[index].intent().concentration > 0.0:
		return false
	return enemies[index].can_be_blocked()


func _begin_turn() -> void:
	turn += 1
	hero.is_defending = false
	hero.prepaid_gauge = 0
	hero.evasion = 0.0
	hero.exposure = 0.0
	_emit(BattleEvent.Type.TURN_STARTED, BattleEvent.HERO, BattleEvent.HERO, turn)
	hero.used_this_turn.clear()
	if turn > 1:
		_change_magic(hero.keepsake.magic_per_turn)
	_is_charge_held = enemies.any(
		func(enemy: BattleEnemy) -> bool: return enemy.is_alive() and enemy.intent().watches_gauge()
	)
	var owed: int = hero.actions_owed + hero.actions_lost()
	hero.actions_owed = 0
	var stun: AilmentData = hero.stun()
	hero.lost_this_turn = hero.loses_next_turn or stun != null
	hero.loses_next_turn = false
	if hero.lost_this_turn:
		actions_left = 0
		var cause: StringName = stun.status if stun != null else &""
		_emit(BattleEvent.Type.TURN_LOST, BattleEvent.HERO, BattleEvent.HERO, 0.0, cause)
		await _finish_turn()
	else:
		actions_left = maxi(1, _config.actions_per_turn - owed)
		_is_turn_fresh = true


func _finish_turn() -> void:
	_summons_attack()
	if outcome != Outcome.ONGOING:
		return
	_marks_hurt()
	if outcome != Outcome.ONGOING:
		return
	_curses_hurt()
	if outcome != Outcome.ONGOING:
		return
	# Antes da vez deles: a que trancarem agora vale o próximo turno inteiro.
	_announce_unlock(hero.age_lock())
	await _enemies_attack()
	if outcome != Outcome.ONGOING:
		return
	_floor_burns()
	if outcome != Outcome.ONGOING:
		return
	for i: int in enemies.size():
		if not enemies[i].is_alive():
			continue
		if enemies[i].regrow_shell():
			_emit(BattleEvent.Type.SHELL_RESTORED, BattleEvent.HERO, i)
		for curse: ActiveCurse in enemies[i].age_curses():
			_emit(BattleEvent.Type.CURSE_ENDED, BattleEvent.HERO, i, 0.0, curse.data.status)
		if enemies[i].age_rally():
			_emit(BattleEvent.Type.RALLY_ENDED, i, i)
		# Só entre um turno e outro: a proibição nunca muda no meio da vez do herói.
		if enemies[i].advance_phase():
			_emit(BattleEvent.Type.PHASE_STARTED, i, BattleEvent.HERO, enemies[i].phase)
		if enemies[i].starts_talk():
			_emit(BattleEvent.Type.TALK, BattleEvent.HERO, i)
	_ailments_hurt()
	_catch_breath()
	_drinks_work()
	var barrier: ActiveBarrier = hero.age_barrier()
	if barrier != null:
		_emit(BattleEvent.Type.BARRIER_ENDED, BattleEvent.HERO, BattleEvent.HERO, 0.0, barrier.data.status)
	_announce_intents()
	await _begin_turn()


func _use_skill(skill: SkillData, target: int, card: int) -> void:
	var is_crooked: bool = skill.follows_aim and hero.aim() == BattleHero.Aim.CROOKED
	var multiplier: float = hero.shot_multiplier if skill.follows_aim else 1.0
	var gauge_before: int = hero.gauge
	_strength = hero.strength_of(skill)
	hero.used_this_turn.append(skill.id)
	if skill.is_once_per_battle:
		hero.spent_skills.append(skill.id)
	# Com o gasto da barra perdoado, o golpe sai com a mesma força de sempre.
	var gauge_spent: int = hero.gauge if skill.empties_gauge else skill.gauge_cost
	var gauge_kept: int = gauge_spent if hero.spares_gauge() else floori(gauge_spent * skill.gauge_returned)
	var extra_power: float = skill.power_per_gauge * gauge_spent + skill.power_per_magic * hero.magic_cost(skill)
	_emit(BattleEvent.Type.ACTION, BattleEvent.HERO, _target_mark(skill, target), float(is_crooked), skill.id)
	# A flecha torta só acerta depois do ricochete.
	if not is_crooked:
		await _ask_attack_press(skill, extra_power)
	_pay_magic(skill)
	_change_gauge(skill.gauge_gain - gauge_spent + gauge_kept)
	_spend_inks(skill)
	if _deals_damage(skill, extra_power):
		if not skill.ink_cost.is_empty():
			multiplier *= hero.mix_ink(skill)
		if not is_crooked:
			multiplier *= _spend_boosts(skill.follows_aim)
	# Antes de escolher os alvos: o fogo pode trazer alguém do fundo.
	_change_floor(skill.floor_effect)
	var targets: Array[int] = _targets_of(skill, target)
	if skill.flushes_drinks():
		_flush_drinks(skill)
	if skill.takes_summon:
		_dismiss_summon(0)
	if skill.drink != null:
		_drink(skill.drink)
	for drink: DrinkData in skill.extra_drinks:
		_add_dose(ActiveDrink.new(drink, true))
	if skill.card_use != SkillData.CardUse.NONE:
		await _use_cards(skill, target, card)
		return
	if skill.next_card != null:
		hero.hand.mark(skill.next_card)
		_emit(BattleEvent.Type.HAND_CHANGED)
	if skill.gathered_card != null:
		hero.hand.gather(skill.gathered_card)
		_emit(BattleEvent.Type.HAND_CHANGED)
	if skill.barrier != null:
		var is_new: bool = hero.barrier == null
		hero.barrier = ActiveBarrier.new(skill.barrier)
		if is_new:
			_emit(BattleEvent.Type.BARRIER_ADDED, BattleEvent.HERO, BattleEvent.HERO, 0.0, skill.barrier.status)
	_help_hero(skill, gauge_spent)
	if skill.summon != null:
		_call_summons(skill)
	if skill.summon_strength > 0.0:
		_summons_act(skill.summon_strength)
		return
	if skill.evasion > 0.0:
		hero.evasion = skill.evasion + skill.evasion_per_gauge * hero.gauge
		if skill.evasion < 1.0:
			hero.evasion = maxf(0.0, hero.evasion - hero.weapon.evasion_cut)
		_ready_boosts(TreeNodeData.BoostAfter.HIDING)
	hero.exposure = maxf(hero.exposure, skill.exposure)
	if is_crooked:
		var hit: int = ricochet_target(target)
		multiplier *= hero.data.aim.same_target_multiplier if hit == target else hero.data.aim.ricochet_multiplier
		multiplier *= hero.weapon.ricochet_multiplier
		targets = [hit]
		_emit(BattleEvent.Type.RICOCHET, BattleEvent.HERO, hit)
		await _ask_attack_press(skill, extra_power)
	if skill.bounces > 0:
		_bounce(skill, target, multiplier, extra_power)
		return
	for index: int in targets:
		_strike(skill, index, multiplier, extra_power)
		if enemies[index].is_alive():
			var marks: int = skill.marks + floori(skill.marks_per_gauge * gauge_before)
			_change_marks(index, marks + (skill.marks_on_fire if ground.is_burning() else 0))
		if outcome != Outcome.ONGOING:
			return
	if skill.follows_aim:
		if is_crooked:
			_ready_boosts(TreeNodeData.BoostAfter.CROOKED)
		hero.spend_shot(_rng)
		_announce_aim()
	elif skill.steady_shots > 0:
		hero.steady(skill)
		_announce_aim()
	_charge_full_gauge()


func _deals_damage(skill: SkillData, extra_power: float) -> bool:
	var is_attack: bool = skill.scope != SkillData.Scope.HERO and skill.card_use == SkillData.CardUse.NONE
	return is_attack and skill.power + skill.power_per_mark + skill.own_missing_life_power + extra_power > 0.0


func _ready_boosts(cause: TreeNodeData.BoostAfter) -> void:
	for node: TreeNodeData in hero.ready_boosts(cause):
		if node.boost_status != &"":
			_emit(BattleEvent.Type.BOOST_ADDED, BattleEvent.HERO, BattleEvent.HERO, 0.0, node.boost_status)


func _spend_boosts(is_straight_shot: bool) -> float:
	var multiplier: float = 1.0
	for node: TreeNodeData in hero.take_boosts(is_straight_shot):
		multiplier *= node.boost_multiplier
		if node.boost_status != &"":
			_emit(BattleEvent.Type.BOOST_ENDED, BattleEvent.HERO, BattleEvent.HERO, 0.0, node.boost_status)
	return multiplier


func _call_summons(skill: SkillData) -> void:
	var calls: int = skill.summon.limit if skill.fills_summons else 1
	for i: int in calls:
		if hero.has_room_for(skill.summon):
			hero.summons.append(ActiveSummon.new(skill.summon, hero.weapon.summon_turns))
			_emit(BattleEvent.Type.SUMMONED)


# Cada pulo procura o próximo de pé. Sozinho, o mesmo inimigo leva todos.
func _bounce(skill: SkillData, target: int, multiplier: float, extra_power: float) -> void:
	for jump: int in skill.bounces:
		if jump > 0:
			target = ricochet_target(target)
			if not can_reach(target):
				return
			_emit(BattleEvent.Type.RICOCHET, BattleEvent.HERO, target)
		_strike(skill, target, multiplier, extra_power)
		if outcome != Outcome.ONGOING:
			return


# Para o espelho e para a tranca. Quem joga carta deu o golpe da carta.
func _remember(skill: SkillData) -> void:
	var taught: SkillData = hero.taught_skill(skill)
	if taught != null:
		hero.last_taught_skill = taught
	if skill.is_free:
		return
	var is_card: bool = skill.card_use in [
		SkillData.CardUse.PLAY, SkillData.CardUse.REPEAT, SkillData.CardUse.PLAY_NEXT, SkillData.CardUse.PLAY_WITH_SLEEVE
	]
	hero.last_skill = hero.data.card_skill(hero.hand.last_played) if is_card else skill
	hero.last_skill_damage = _dealt


func _announce_unlock(skill: SkillData) -> void:
	if skill != null:
		_emit(BattleEvent.Type.SKILL_UNLOCKED, BattleEvent.HERO, BattleEvent.HERO, 0.0, skill.id)


# A habilidade que sai fiado, ou por conta da lembrança, gasta a vantagem, não a magia.
func _pay_magic(skill: SkillData) -> void:
	var restored: int = skill.magic_restored
	if skill.card_use == SkillData.CardUse.REDRAW:
		restored = maxi(0, restored - hero.weapon.redraw_magic_cut)
	_change_magic(restored - hero.magic_cost(skill))
	if hero.uses_free_magic(skill):
		hero.has_free_magic = false
		_emit(BattleEvent.Type.BOOST_ENDED, BattleEvent.HERO, BattleEvent.HERO, 0.0, hero.keepsake.first_magic_status)
	if skill.magic_cost > 0 and hero.credit != null:
		_emit(BattleEvent.Type.BOOST_ENDED, BattleEvent.HERO, BattleEvent.HERO, 0.0, hero.credit.hero_status)
		hero.credit = null


func _help_hero(skill: SkillData, gauge_spent: int) -> void:
	if skill.makes_next_free:
		hero.credit = skill
	if skill.next_card_multiplier > 1.0:
		hero.charge = skill
	if skill.saves_next_marks:
		hero.mark_saver = skill
	if skill.hero_status != &"":
		_emit(BattleEvent.Type.BOOST_ADDED, BattleEvent.HERO, BattleEvent.HERO, 0.0, skill.hero_status)
	if skill.clears_ailments:
		_clear_ailments()
	var heal_ratio: float = skill.heal_ratio + skill.heal_per_gauge * gauge_spent
	if heal_ratio > 0.0 and hero.life < hero.max_life:
		_emit(BattleEvent.Type.HEAL, BattleEvent.HERO, BattleEvent.HERO, hero.heal(hero.max_life * heal_ratio))


func _clear_ailments() -> void:
	for active: ActiveAilment in hero.ailments:
		_emit(BattleEvent.Type.AILMENT_ENDED, BattleEvent.HERO, BattleEvent.HERO, 0.0, active.data.status)
	hero.ailments.clear()
	_announce_unlock(hero.unlock())


func _spend_inks(skill: SkillData) -> void:
	for i: int in skill.ink_cost.size():
		_change_ink(i, -skill.ink_cost[i])
	var gain: int = skill.ink_gain + (hero.bonus_ink() if skill == hero.data.basic_attack else 0)
	for dose: int in gain:
		_change_ink(hero.scarcest_ink(), 1)
	if skill.refills_inks:
		for i: int in hero.inks.size():
			_change_ink(i, hero.data.lab.maximum)


func _change_ink(index: int, difference: int) -> void:
	var value: int = clampi(hero.inks[index] + difference, 0, hero.data.lab.maximum)
	if value != hero.inks[index]:
		hero.inks[index] = value
		_emit(BattleEvent.Type.INK_CHANGED, BattleEvent.HERO, index, value)


# Dose repetida soma. Acima do limite, perde todas e a próxima ação.
func _drink(drink: DrinkData) -> void:
	if hero.data.lab == null:
		if hero.renew_drink(drink):
			_emit(BattleEvent.Type.DRINK_ADDED, BattleEvent.HERO, BattleEvent.HERO, 1.0, drink.status)
		return
	if hero.doses() < hero.dose_limit():
		_add_dose(ActiveDrink.new(drink))
		return
	if hero.sheds_oldest_dose():
		var oldest: ActiveDrink = hero.drinks[hero.drinks.find_custom(func(dose: ActiveDrink) -> bool: return not dose.is_extra)]
		hero.drinks.erase(oldest)
		_end_dose(oldest)
		_add_dose(ActiveDrink.new(drink))
		return
	_emit(BattleEvent.Type.OVERDOSE)
	_clear_drinks()
	if actions_left > 0:
		actions_left -= 1
	else:
		hero.actions_owed = 1


func _add_dose(dose: ActiveDrink) -> void:
	hero.drinks.append(dose)
	_emit(BattleEvent.Type.DRINK_ADDED, BattleEvent.HERO, BattleEvent.HERO, float(not dose.is_extra), dose.data.status)


func _end_dose(dose: ActiveDrink) -> void:
	_emit(BattleEvent.Type.DRINK_ENDED, BattleEvent.HERO, BattleEvent.HERO, float(not dose.is_extra), dose.data.status)


func _clear_drinks() -> void:
	for active: ActiveDrink in hero.drinks:
		_end_dose(active)
	hero.drinks.clear()


func _flush_drinks(skill: SkillData) -> void:
	var gain: int = skill.inks_per_drink * hero.drinks.size()
	var healed: float = hero.max_life * skill.heal_per_drink * hero.drinks.size()
	_clear_drinks()
	if healed > 0.0 and hero.life < hero.max_life:
		_emit(BattleEvent.Type.HEAL, BattleEvent.HERO, BattleEvent.HERO, hero.heal(healed))
	for i: int in hero.inks.size():
		_change_ink(i, gain)


# Fim do turno: as doses curam antes de perder força.
func _drinks_work() -> void:
	for active: ActiveDrink in hero.drinks:
		if active.data.heal_ratio > 0.0 and hero.life < hero.max_life:
			var healed: float = hero.heal(hero.max_life * active.data.heal_ratio)
			_emit(BattleEvent.Type.HEAL, BattleEvent.HERO, BattleEvent.HERO, healed)
	for active: ActiveDrink in hero.age_drinks():
		_end_dose(active)


# O mal cobra, mas deixa o herói de pé.
func _ailments_hurt() -> void:
	for active: ActiveAilment in hero.ailments:
		var damage: float = minf(hero.max_life * active.data.life_ratio_per_turn, maxf(0.0, hero.life - 1.0))
		if damage > 0.0:
			hero.take_damage(damage)
			_emit(BattleEvent.Type.AILMENT_HURT, BattleEvent.HERO, BattleEvent.HERO, damage, active.data.status)
	_end_ailments(hero.age_ailments())


func _end_ailments(ended: Array[ActiveAilment]) -> void:
	for active: ActiveAilment in ended:
		_emit(BattleEvent.Type.AILMENT_ENDED, BattleEvent.HERO, BattleEvent.HERO, 0.0, active.data.status)


func _use_cards(skill: SkillData, target: int, index: int) -> void:
	var played: Array[CardData] = []
	match skill.card_use:
		SkillData.CardUse.PLAY:
			played = [hero.hand.take(index)]
		SkillData.CardUse.REPEAT:
			played.resize(skill.card_repeats)
			played.fill(hero.hand.last_played)
		SkillData.CardUse.PLAY_WITH_SLEEVE:
			played = [hero.hand.take(index), hero.hand.take(CardHand.SLEEVE)]
		SkillData.CardUse.PLAY_NEXT:
			# A do topo sai antes de a escolhida puxar outra para a mão.
			var next: CardData = hero.hand.take_next()
			played = [hero.hand.take(index), next]
		SkillData.CardUse.PLAY_UNTIL_REPEAT:
			var drawn: CardData = hero.hand.take_next()
			while drawn not in played:
				played.append(drawn)
				drawn = hero.hand.take_next()
			played.append(drawn)
		SkillData.CardUse.PLAY_HAND:
			played = hero.hand.take_all()
		SkillData.CardUse.REDRAW:
			hero.hand.take_all()
		SkillData.CardUse.KEEP:
			hero.hand.keep(index)
	_emit(BattleEvent.Type.HAND_CHANGED)
	for i: int in played.size():
		var strength: float = skill.card_strength - skill.card_falloff * i
		# Quem caiu no meio da chuva passa a vez de alvo para o próximo.
		await _play_card(played[i], target if can_reach(target) else _first_reachable(), strength)
		if outcome != Outcome.ONGOING:
			return


func _play_card(card: CardData, target: int, card_strength: float) -> void:
	var combo: CardHand.Combo = hero.hand.record(card)
	var hits_all: bool = combo == CardHand.Combo.ALL_DIFFERENT
	var strength: float = hero.data.deck.same_multiplier if combo == CardHand.Combo.ALL_SAME else 1.0
	_emit(
		BattleEvent.Type.CARD_PLAYED, BattleEvent.HERO,
		BattleEvent.ALL_ENEMIES if hits_all else target, combo, card.id
	)
	var skill: SkillData = hero.data.card_skill(card)
	await _ask_attack_press(skill)
	_change_magic(roundi(skill.magic_restored * strength))
	if combo == CardHand.Combo.ALL_SAME and skill.heal_on_same > 0.0 and hero.life < hero.max_life:
		_emit(BattleEvent.Type.HEAL, BattleEvent.HERO, BattleEvent.HERO, hero.heal(hero.max_life * skill.heal_on_same))
	card_strength *= _spend_boosts(false)
	if hero.charge != null:
		card_strength *= hero.charge.next_card_multiplier
		_emit(BattleEvent.Type.BOOST_ENDED, BattleEvent.HERO, BattleEvent.HERO, 0.0, hero.charge.hero_status)
		hero.charge = null
	for i: int in enemies.size():
		if can_reach(i) and (hits_all or i == target):
			_strike(skill, i, strength * card_strength, 0.0, strength)
			if outcome != Outcome.ONGOING:
				return
	if hits_all:
		_ready_boosts(TreeNodeData.BoostAfter.SEQUENCE)


func _announce_aim() -> void:
	_emit(BattleEvent.Type.AIM_CHANGED, BattleEvent.HERO, BattleEvent.HERO, hero.aim())


# A barra cheia cobra em vida, mas deixa o herói de pé: morto não paga.
func _charge_full_gauge() -> void:
	var gauge: GaugeData = hero.data.gauge
	if gauge == null or gauge.life_charged_when_full <= 0.0 or hero.gauge < gauge.maximum or _is_charge_held:
		return
	var charged: float = minf(hero.max_life * gauge.life_charged_when_full, maxf(0.0, hero.life - 1.0))
	hero.take_damage(charged)
	_emit(BattleEvent.Type.LIFE_CHARGED, BattleEvent.HERO, BattleEvent.HERO, charged)
	_change_gauge(gauge.value_after_charge - hero.gauge)
	var target: int = _first_reachable()
	if hero.charge_power() > 0.0 and target >= 0:
		var damage: float = _calculator.calculate(hero.charge_power(), hero.attack(), enemies[target].defense())
		_hurt_enemy(target, damage * cover_of(target), BattleEvent.Type.CHARGE_HURT)


func _targets_of(skill: SkillData, target: int) -> Array[int]:
	var targets: Array[int] = []
	match skill.scope:
		SkillData.Scope.ENEMY:
			targets.append(target)
		SkillData.Scope.ALL_ENEMIES:
			for i: int in enemies.size():
				if can_reach(i) and _has_required_status(skill, i) and _accepts_curse(skill, i):
					targets.append(i)
	return targets


func _target_mark(skill: SkillData, target: int) -> int:
	match skill.scope:
		SkillData.Scope.ENEMY:
			return target
		SkillData.Scope.ALL_ENEMIES:
			return BattleEvent.ALL_ENEMIES
	return BattleEvent.HERO


func _strike(
	skill: SkillData, target: int, multiplier: float, extra_power: float, curse_strength: float = 1.0
) -> void:
	var enemy: BattleEnemy = enemies[target]
	var power: float = skill.power + skill.missing_life_power * enemy.missing_life_ratio() + extra_power
	power += skill.power_per_mark * enemy.marks + skill.own_missing_life_power * hero.missing_life_ratio()
	if skill.spends_marks:
		_spend_marks(target)
	var element: float = 1.0
	if skill.consumed_status != &"" and skill.consumed_status in enemy.statuses:
		var is_worn: bool = skill.consumed_status in enemy.worn_statuses
		element = hero.second_consumed_multiplier() if is_worn else skill.consumed_multiplier + hero.weapon.consumed_bonus
		if hero.second_consumed_multiplier() > 0.0 and not is_worn:
			enemy.worn_statuses.append(skill.consumed_status)
			_emit(BattleEvent.Type.STATUS_SPARED, BattleEvent.HERO, target, 0.0, skill.consumed_status)
		elif hero.spares_status(skill) and not enemy.was_spared:
			enemy.was_spared = true
			_emit(BattleEvent.Type.STATUS_SPARED, BattleEvent.HERO, target, 0.0, skill.consumed_status)
		else:
			enemy.statuses.erase(skill.consumed_status)
			enemy.worn_statuses.erase(skill.consumed_status)
			_emit(BattleEvent.Type.STATUS_REMOVED, BattleEvent.HERO, target, 0.0, skill.consumed_status)
		if enemy.break_shell(skill.consumed_status):
			_emit(BattleEvent.Type.SHELL_BROKEN, BattleEvent.HERO, target)
	if skill.execution_life > 0.0 and not enemy.data.is_boss and enemy.life <= enemy.max_life * skill.execution_life:
		_emit(BattleEvent.Type.EXECUTED, BattleEvent.HERO, target)
		_hurt_enemy(target, enemy.life, BattleEvent.Type.DAMAGE)
		return
	if skill.gauge_on_weak > 0 and enemy.life <= enemy.max_life * skill.weak_life:
		_change_gauge(skill.gauge_on_weak)
	var life_before: float = enemy.life
	if power > 0.0 and _strength <= 0.0:
		_emit(BattleEvent.Type.BLUNTED, BattleEvent.HERO, target)
	elif power > 0.0:
		for hit: int in skill.hits:
			if enemy.is_alive():
				_damage_enemy(target, power * multiplier, element, skill.concentration_multiplier)
	if skill.life_steal > 0.0 and hero.life < hero.max_life and outcome == Outcome.ONGOING:
		var stolen: float = hero.heal((life_before - enemy.life) * skill.life_steal)
		_emit(BattleEvent.Type.HEAL, BattleEvent.HERO, BattleEvent.HERO, stolen)
	if not enemy.is_alive():
		return
	_block_intent(target, skill.intent_effect)
	if skill.curse != null and enemy.add_curse(skill.curse, curse_strength):
		_emit(BattleEvent.Type.STATUS_ADDED, BattleEvent.HERO, target, 0.0, skill.curse.status)
	_add_status(target, skill.applied_status)


func _spend_marks(target: int) -> void:
	if hero.mark_saver == null:
		_change_marks(target, -enemies[target].marks)
		return
	_emit(BattleEvent.Type.BOOST_ENDED, BattleEvent.HERO, BattleEvent.HERO, 0.0, hero.mark_saver.hero_status)
	hero.mark_saver = null


func _add_status(target: int, status: StringName) -> void:
	enemies[target].worn_statuses.erase(status)
	if status != &"" and status not in enemies[target].statuses:
		enemies[target].statuses.append(status)
		_emit(BattleEvent.Type.STATUS_ADDED, BattleEvent.HERO, target, 0.0, status)


# O que o herói incorporou não passa para os espíritos em campo.
func _damage_enemy(
	target: int, power: float, element: float = 1.0, concentration_multiplier: float = 1.0, is_summon: bool = false
) -> void:
	element *= enemies[target].taken_multiplier() * hero.bonus_multiplier(enemies[target])
	element *= 1.0 if is_summon else hero.hit_multiplier() * _strength * _press_attack
	var damage: float = _calculator.calculate(power, hero.attack(), enemies[target].defense(), element) * cover_of(target)
	_hurt_enemy(target, damage, BattleEvent.Type.DAMAGE, &"", concentration_multiplier)


func _hurt_enemy(
	target: int, damage: float, type: BattleEvent.Type, key: StringName = &"", concentration_multiplier: float = 1.0
) -> void:
	var enemy: BattleEnemy = enemies[target]
	var covered: Array = range(enemies.size()).filter(is_covered)
	enemy.take_damage(damage)
	if type == BattleEvent.Type.DAMAGE:
		_dealt += damage
	_emit(type, BattleEvent.HERO, target, damage, key)
	if not enemy.is_alive():
		_emit(BattleEvent.Type.DEATH, BattleEvent.HERO, target)
		for i: int in covered:
			if enemies[i].is_alive() and not is_covered(i):
				_emit(BattleEvent.Type.COVER_ENDED, BattleEvent.HERO, i)
		if _first_alive() < 0:
			_finish(Outcome.VICTORY)
	else:
		_shake_concentration(target, damage * concentration_multiplier)


# Dano de qualquer origem conta. Quando a concentração acaba, a magia falha.
func _shake_concentration(target: int, damage: float) -> void:
	var enemy: BattleEnemy = enemies[target]
	if enemy.concentration <= 0.0 or not enemy.can_be_blocked():
		return
	enemy.concentration = maxf(0.0, enemy.concentration - damage)
	var full: float = enemy.max_life * enemy.intent().concentration
	_emit(BattleEvent.Type.CONCENTRATION_CHANGED, BattleEvent.HERO, target, enemy.concentration / full)
	if enemy.concentration == 0.0:
		enemy.blocked = SkillData.IntentEffect.CANCEL
		_emit(BattleEvent.Type.SPELL_BROKEN, BattleEvent.HERO, target, 0.0, enemy.intent().id)


func _use_item(item: ItemData, target: int) -> void:
	items[item] -= 1
	items_used += 1
	_emit(BattleEvent.Type.ACTION, BattleEvent.HERO, target if item.needs_target() else BattleEvent.HERO, 0.0, item.id)
	if item.life_ratio > 0.0:
		var ratio: float = (item.life_ratio + hero.data.item_life_bonus()) * hero.keepsake.item_multiplier
		_emit(BattleEvent.Type.HEAL, BattleEvent.HERO, BattleEvent.HERO, hero.heal(hero.max_life * ratio))
	_change_magic(roundi(hero.data.magic * item.magic_ratio))
	if item.clears_ailments:
		_clear_ailments()
	if item.needs_target():
		_throw(item, target)


# O arremesso não depende da força do herói: vale igual para todos.
func _throw(item: ItemData, target: int) -> void:
	var enemy: BattleEnemy = enemies[target]
	var damage: float = item.power * enemy.taken_multiplier() * cover_of(target)
	_hurt_enemy(target, damage, BattleEvent.Type.DAMAGE)
	if item.breaks_spell and enemy.is_alive():
		_shake_concentration(target, enemy.concentration)


# Os inimigos ainda agem antes de o herói escapar.
func _flee() -> void:
	actions_left = 0
	await _enemies_attack()
	if outcome == Outcome.ONGOING:
		_finish(Outcome.FLED)


func _summons_attack() -> void:
	_summons_act(1.0)
	if outcome != Outcome.ONGOING:
		return
	# O tempo passa antes do golpe dos inimigos: quem acabou de sair não absorve dano.
	for i: int in range(hero.summons.size() - 1, -1, -1):
		hero.summons[i].turns_left -= 1
		if hero.summons[i].turns_left == 0:
			_dismiss_summon(i)


func _dismiss_summon(index: int) -> void:
	hero.summons.remove_at(index)
	_emit(BattleEvent.Type.SUMMON_ENDED, BattleEvent.HERO, BattleEvent.HERO, index)


func _summons_act(strength: float) -> void:
	for i: int in hero.summons.size():
		var summon: SummonData = hero.summons[i].data
		if summon.heal_ratio > 0.0 and hero.life < hero.max_life:
			_emit(BattleEvent.Type.SUMMON_HEAL, BattleEvent.HERO, BattleEvent.HERO, i)
			var healed: float = hero.heal(hero.max_life * summon.heal_ratio * strength)
			_emit(BattleEvent.Type.HEAL, BattleEvent.HERO, BattleEvent.HERO, healed)
		if summon.power <= 0.0:
			continue
		var target: int = _first_reachable()
		if target < 0:
			continue
		var power_ratio: float = hero.weapon.summon_multiplier * (1.0 + summon.full_gauge_bonus * hero.gauge_ratio())
		_emit(BattleEvent.Type.SUMMON_ATTACK, BattleEvent.HERO, target, i)
		_damage_enemy(target, summon.power * strength * power_ratio, 1.0, 1.0, true)
		if outcome != Outcome.ONGOING:
			return
		_block_intent(target, summon.intent_effect)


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
			_hurt_enemy(i, hero.attack() * (marks.attack_ratio_per_mark + hero.weapon.mark_ratio_bonus) * enemy.marks, BattleEvent.Type.MARKS_HURT)
			if outcome != Outcome.ONGOING:
				return
		if enemy.is_alive() and not enemy.keeps_marks():
			_change_marks(i, -marks.lost_per_turn)


func _curses_hurt() -> void:
	for i: int in enemies.size():
		for curse: ActiveCurse in enemies[i].curses.duplicate():
			if not enemies[i].is_alive():
				break
			if curse.data.burst_power > 0.0 and curse.turns_left <= 1:
				_burst(i, curse.data)
				if outcome != Outcome.ONGOING:
					return
			var grown: int = _change_marks(i, curse.data.marks_per_turn)
			if curse.data.attack_ratio_per_turn <= 0.0 or grown < curse.data.marks_per_turn:
				continue
			var damage: float = hero.attack() * curse.data.attack_ratio_per_turn
			_hurt_enemy(i, damage, BattleEvent.Type.CURSE_HURT, curse.data.status)
			if outcome != Outcome.ONGOING:
				return


func _burst(target: int, curse: CurseData) -> void:
	var enemy: BattleEnemy = enemies[target]
	var element: float = 1.0
	if curse.burst_status in enemy.statuses:
		element = curse.burst_multiplier
		enemy.statuses.erase(curse.burst_status)
		_emit(BattleEvent.Type.CURSE_ENDED, BattleEvent.HERO, target, 0.0, curse.burst_status)
	element *= enemy.taken_multiplier() * hero.bonus_multiplier(enemy)
	var damage: float = _calculator.calculate(curse.burst_power, hero.attack(), enemy.defense(), element)
	var reached: Array = range(enemies.size()).filter(func(i: int) -> bool: return i != target and can_reach(i))
	_hurt_enemy(target, damage * cover_of(target), BattleEvent.Type.CURSE_HURT, curse.status)
	if curse.burst_splash <= 0.0:
		return
	for i: int in reached:
		if outcome == Outcome.ONGOING:
			_hurt_enemy(i, damage * curse.burst_splash * cover_of(i), BattleEvent.Type.CURSE_HURT, curse.status)


## Devolve quantas entraram ou saíram de verdade.
func _change_marks(target: int, difference: int) -> int:
	if hero.data.marks == null:
		return 0
	var enemy: BattleEnemy = enemies[target]
	var before: int = enemy.marks
	enemy.marks = clampi(before + difference, 0, hero.data.marks.maximum)
	if enemy.marks != before:
		_emit(BattleEvent.Type.MARKS_CHANGED, BattleEvent.HERO, target, enemy.marks)
	return enemy.marks - before


func _block_intent(target: int, effect: SkillData.IntentEffect) -> void:
	var enemy: BattleEnemy = enemies[target]
	if effect != SkillData.IntentEffect.NONE and enemy.is_alive() and enemy.can_be_blocked():
		enemy.blocked = effect
		_emit(BattleEvent.Type.INTENT_BLOCKED, BattleEvent.HERO, target, 0.0, enemy.intent().id)


func _enemies_attack() -> void:
	for i: int in enemies.size():
		if not enemies[i].is_alive():
			continue
		var life_before: float = hero.life
		var has_struck: bool = await _enemy_attacks(i)
		if not hero.is_alive():
			_stand_up()
		if not hero.is_alive():
			_emit(BattleEvent.Type.DEATH, i)
			_finish(Outcome.DEFEAT)
			return
		if has_struck and enemies[i].is_alive():
			_end_hit_curses(i, life_before - hero.life + _press_saved)
		if outcome != Outcome.ONGOING:
			return
		_catch_breath()


# A árvore o reergue uma vez por luta, quando a vida cai demais.
func _catch_breath() -> void:
	var node: TreeNodeData = hero.second_wind()
	if node == null:
		return
	_emit(BattleEvent.Type.SECOND_WIND)
	_emit(BattleEvent.Type.HEAL, BattleEvent.HERO, BattleEvent.HERO, hero.heal(hero.max_life * node.second_wind_heal))
	if hero.data.gauge != null:
		_change_gauge(hero.data.gauge.maximum)


# A peça guardada para esta hora acende uma vez e acaba.
func _stand_up() -> void:
	var piece: GearData = hero.reviver()
	if piece == null or enemies.any(func(enemy: BattleEnemy) -> bool: return enemy.data.denies_revival):
		return
	spent_gear = piece
	hero.gear.erase(spent_gear)
	_emit(BattleEvent.Type.REVIVED, BattleEvent.HERO, BattleEvent.HERO, 0.0, spent_gear.id)
	_emit(BattleEvent.Type.HEAL, BattleEvent.HERO, BattleEvent.HERO, hero.heal(hero.max_life * spent_gear.revive_ratio))


# Devolve false se ele não bateu: perdeu a vez ou só ajudou os outros.
func _enemy_attacks(index: int) -> bool:
	var enemy: BattleEnemy = enemies[index]
	_press_saved = 0.0
	if enemy.blocked != SkillData.IntentEffect.NONE:
		enemy.skip_turn()
		_emit(BattleEvent.Type.TURN_SKIPPED, index, index)
		_change_magic(hero.skip_magic())
		return false
	var move: EnemyMoveData = enemy.intent()
	enemy.advance_intent()
	var used: int = enemy.count_use(move)
	var power: float = move.power + move.power_per_use * used
	var growth: float = 1.0
	if move.mirror_ratio > 0.0:
		power = clampf(hero.last_skill_damage * move.mirror_ratio, power, move.mirror_limit)
	var drained: int = 0 if hero.is_defending else mini(hero.magic, move.magic_drain)
	if drained < move.magic_drain and not hero.is_defending:
		growth *= move.dry_multiplier
	if ground.is_burning():
		growth *= move.burning_multiplier
	if enemy.is_submerged:
		enemy.is_submerged = false
		_emit(BattleEvent.Type.SURFACED, BattleEvent.HERO, index)
	_emit(BattleEvent.Type.ACTION, index, BattleEvent.HERO, 0.0, move.id)
	if hero.dodges_everything():
		_emit(BattleEvent.Type.DODGED, index)
		_finish_move(index, move)
		return false
	var strikes: bool = power > 0.0 or move.life_ratio > 0.0
	# Antes de quebrar a barreira: a tela abre o anel no golpe, que tem de ser o último evento.
	if strikes:
		_press_defense = await _ask_press(_config.on_time_defense)
	if move.breaks_barrier and hero.barrier != null:
		var broken: StringName = hero.barrier.data.status
		hero.barrier = null
		_emit(BattleEvent.Type.BARRIER_ENDED, BattleEvent.HERO, BattleEvent.HERO, 0.0, broken)
	if strikes:
		var share: float = _share_of_life(move, used) * growth
		var blow: float = _hit_hero(index, move, power * growth, share)
		_press_defense = 1.0
		_burn_on_barrier(index, blow)
	if not enemy.is_alive():
		return true
	if hero.is_alive():
		_take_magic(index, move, drained)
		_lock_skill(index, move)
		_rob(index, move)
		_spoil(index, move)
	_finish_move(index, move)
	if hero.is_alive() and strikes:
		_charge_gauge_when_hit()
	for i: int in extra_hits(enemy):
		if hero.is_alive() and enemy.is_alive():
			_emit(BattleEvent.Type.ACTION, index, BattleEvent.HERO, 0.0, enemy.data.extra_move.id)
			_hit_hero(index, enemy.data.extra_move, enemy.data.extra_move.power, _share_of_life(enemy.data.extra_move))
	return strikes


# O que o golpe faz fora do herói.
func _finish_move(index: int, move: EnemyMoveData) -> void:
	_help_allies(index, move)
	_change_floor(move.floor_effect)
	if move.dives:
		enemies[index].is_submerged = true
		_emit(BattleEvent.Type.SUBMERGED, BattleEvent.HERO, index)


# Defender segura a carteira e os cartuchos.
func _rob(index: int, move: EnemyMoveData) -> void:
	if hero.is_defending:
		return
	if move.empties_ink and not hero.inks.is_empty():
		var ink: int = hero.fullest_ink()
		_change_ink(ink, -hero.inks[ink])
	var taken: int = ceili(purse * move.coin_ratio)
	if taken <= 0:
		return
	purse -= taken
	stolen_coins += taken
	_emit(BattleEvent.Type.COINS_STOLEN, index, BattleEvent.HERO, taken)
	if move.heal_per_theft > 0.0:
		_heal_enemy(index, enemies[index].max_life * move.heal_per_theft)


# Mexe no que é próprio do herói. Defender evita.
func _spoil(index: int, move: EnemyMoveData) -> void:
	if hero.is_defending:
		return
	_change_gauge(move.gauge_change)
	_change_marks(index, -ceili(enemies[index].marks * move.mark_loss))
	if move.discards_best_card and hero.hand != null:
		hero.hand.discard_best()
		_emit(BattleEvent.Type.HAND_CHANGED)


func _take_magic(index: int, move: EnemyMoveData, amount: int) -> void:
	if amount <= 0:
		return
	_emit(BattleEvent.Type.MAGIC_DRAINED, index, BattleEvent.HERO, amount)
	_change_magic(-amount)
	if move.heal_per_magic > 0.0:
		_heal_enemy(index, enemies[index].max_life * move.heal_per_magic * amount)


# O ataque básico nunca fica trancado.
func _lock_skill(index: int, move: EnemyMoveData) -> void:
	if move.lock_turns <= 0 or hero.is_defending or hero.last_taught_skill == null:
		return
	if hero.locked_skill != hero.last_taught_skill:
		_announce_unlock(hero.unlock())
	hero.lock(hero.last_taught_skill, move.lock_turns)
	_emit(BattleEvent.Type.SKILL_LOCKED, index, BattleEvent.HERO, move.lock_turns, hero.locked_skill.id)


func _help_allies(index: int, move: EnemyMoveData) -> void:
	for i: int in enemies.size():
		if not enemies[i].is_alive():
			continue
		if move.heal_ratio > 0.0:
			_heal_enemy(i, enemies[i].max_life * move.heal_ratio)
		if move.rally_turns > 0 and not _is_recovery_denied(i):
			enemies[i].rally(move.rally_multiplier, move.rally_turns)
			_emit(BattleEvent.Type.RALLIED, index, i)


func _heal_enemy(target: int, amount: float) -> void:
	if enemies[target].life >= enemies[target].max_life or _is_recovery_denied(target):
		return
	var healed: float = enemies[target].heal(amount)
	if healed > 0.0:
		_emit(BattleEvent.Type.ENEMY_HEALED, target, target, healed)


func _is_recovery_denied(target: int) -> bool:
	var blocker: CurseData = enemies[target].recovery_blocker()
	if blocker != null:
		_emit(BattleEvent.Type.RECOVERY_DENIED, BattleEvent.HERO, target, 0.0, blocker.status)
	return blocker != null


# Quem bateu mesmo amaldiçoado paga por isso. Quem perdeu a vez continua amaldiçoado.
# dealt: a vida que o herói perderia para ele sem o aperto do No Ponto.
func _end_hit_curses(index: int, dealt: float) -> void:
	for curse: ActiveCurse in enemies[index].take_hit_curses():
		_emit(BattleEvent.Type.CURSE_ENDED, BattleEvent.HERO, index, 0.0, curse.data.status)
		if curse.data.punish_power > 0.0:
			var damage: float = _calculator.calculate(
				curse.data.punish_power, hero.attack(), enemies[index].defense()
			)
			_hurt_enemy(index, damage, BattleEvent.Type.PUNISHED, curse.data.status)
			if not enemies[index].is_alive():
				return
		if curse.data.returned_damage > 0.0:
			_hurt_enemy(index, dealt * curse.data.returned_damage, BattleEvent.Type.PUNISHED, curse.data.status)
			if not enemies[index].is_alive():
				return
		_change_marks(index, curse.data.punish_marks)


## Quantas vezes este inimigo bate a mais neste modo.
func extra_hits(enemy: BattleEnemy) -> int:
	return _mode.extra_boss_hits if enemy.data.is_boss and enemy.data.extra_move != null else 0


## Devolve o tamanho do golpe antes de o herói se proteger.
func _hit_hero(index: int, move: EnemyMoveData, power: float, life_share: float) -> float:
	var shelter: float = hero.shelter(_config.defend_multiplier)
	var protection: float = hero.summon_protection()
	protection *= shelter * (1.0 + hero.exposure) * hero.taken_multiplier() * enemies[index].hit_multiplier()
	protection *= hero.weight_of_marks(enemies[index].marks) * _press_defense
	var damage: float = 0.0
	if move.life_ratio > 0.0:
		damage = life_share * _mode.enemy_damage_multiplier * protection
	else:
		damage = _calculator.calculate(
			power, enemies[index].data.attack, hero.defense(), 1.0, _mode.enemy_damage_multiplier, protection
		)
	var unpressed: float = damage / _press_defense
	_press_saved += unpressed - damage
	hero.take_damage(damage)
	_emit(BattleEvent.Type.DAMAGE, index, BattleEvent.HERO, damage)
	_owe_what_was_held(damage, shelter)
	# Quem veio cobrar pode ter derrubado quem batia.
	if not enemies[index].is_alive():
		return 0.0
	if move.drain > 0.0:
		_heal_enemy(index, damage * move.drain)
	# Quem acabou de perder um turno não perde o seguinte.
	var is_spared: bool = move.ailment != null and move.ailment.skips_turn and hero.lost_this_turn
	if move.ailment != null and hero.is_alive() and not hero.is_defending and not is_spared:
		if hero.add_ailment(move.ailment):
			_emit(BattleEvent.Type.AILMENT_ADDED, index, BattleEvent.HERO, 0.0, move.ailment.status)
	return unpressed / shelter if shelter > 0.0 else 0.0


# Conta sobre a vida da ficha, para a vida a mais da nova tentativa ajudar de verdade.
# Defesa bebida também vale aqui.
func _share_of_life(move: EnemyMoveData, used: int = 0) -> float:
	var is_punished: bool = move.punished_skill != &"" and move.punished_skill in hero.used_this_turn
	if move.watches_gauge() and hero.gauge_ratio() >= move.punished_gauge:
		is_punished = true
	var ratio: float = move.punished_life_ratio if is_punished else move.life_ratio + move.life_ratio_per_use * used
	# Nem a vida a mais da lembrança ou da marmita aumenta o golpe.
	return hero.data.life / hero.life_multiplier() * ratio * hero.data.defense / hero.defense()


# Só o que a barreira segurou vira barra. O que a defesa já seguraria sozinha não deixa dívida.
func _owe_what_was_held(damage: float, shelter: float) -> void:
	if hero.barrier == null or hero.barrier.data.gauge_per_life <= 0.0 or not hero.is_alive():
		return
	var held: float = damage / shelter * (hero.own_shelter(_config.defend_multiplier) - shelter) if shelter > 0.0 else 0.0
	_change_gauge(roundi(100.0 * held / hero.max_life * hero.barrier.data.gauge_per_life))
	_charge_full_gauge()


# Uma vez por vez do inimigo: o golpe a mais dos chefes não queima de novo.
func _burn_on_barrier(index: int, blow: float) -> void:
	if hero.barrier == null or not hero.is_alive() or not enemies[index].is_alive():
		return
	var barrier: BarrierData = hero.barrier.data
	_change_gauge(barrier.gauge_per_hit)
	var burn: float = blow * barrier.returned_damage
	if barrier.burn_power > 0.0:
		burn += _calculator.calculate(barrier.burn_power, hero.attack(), enemies[index].defense())
	if burn <= 0.0:
		return
	_hurt_enemy(index, burn, BattleEvent.Type.PUNISHED, barrier.status)
	if enemies[index].is_alive():
		_add_status(index, barrier.applied_status)


func _charge_gauge_when_hit() -> void:
	var gauge: GaugeData = hero.data.gauge
	if gauge == null:
		return
	var gain: int = gauge.gain_when_hit + (gauge.gain_when_hit_defending if hero.is_defending else 0)
	_change_gauge(gain - mini(hero.prepaid_gauge, maxi(0, gain)))
	hero.prepaid_gauge = 0
	if gauge.loses_turn_when_full and hero.gauge >= gauge.maximum and not hero.lost_this_turn and not hero.keeps_turn():
		if hero.keeps_cool():
			hero.actions_owed = 1
			_emit(BattleEvent.Type.KEPT_COOL)
		else:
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
			enemies[i].focus()
			_emit(BattleEvent.Type.INTENT, i, BattleEvent.HERO, 0.0, enemies[i].intent().id)


func _change_floor(effect: FloorData.Effect) -> void:
	if not ground.apply(effect):
		return
	_announce_floor()
	if not ground.is_burning():
		return
	for i: int in enemies.size():
		if not enemies[i].is_alive():
			continue
		if enemies[i].is_submerged:
			_stun(i)
		_heat_shell(i)


func _announce_floor() -> void:
	_emit(BattleEvent.Type.FLOOR_CHANGED, BattleEvent.HERO, ground.turns_left, ground.state)


# O fogo pegou com ele no fundo.
func _stun(index: int) -> void:
	var enemy: BattleEnemy = enemies[index]
	enemy.surface_stunned()
	_emit(BattleEvent.Type.SURFACED, BattleEvent.HERO, index, 1.0)
	_emit(BattleEvent.Type.INTENT_BLOCKED, BattleEvent.HERO, index, 0.0, enemy.intent().id)
	if _config.ground.stun != null and enemy.add_curse(_config.ground.stun):
		_emit(BattleEvent.Type.STATUS_ADDED, BattleEvent.HERO, index, 0.0, _config.ground.stun.status)


func _heat_shell(index: int) -> void:
	if enemies[index].break_shell(_config.ground.shell_breaker):
		_emit(BattleEvent.Type.SHELL_BROKEN, BattleEvent.HERO, index)


# Queima os dois lados, mas deixa o herói de pé.
func _floor_burns() -> void:
	if not ground.is_burning():
		return
	for i: int in enemies.size():
		if not can_reach(i):
			continue
		_heat_shell(i)
		var data: EnemyData = enemies[i].data
		if data.fire_heal_ratio > 0.0:
			_heal_enemy(i, enemies[i].max_life * data.fire_heal_ratio)
		if data.fire_multiplier > 0.0:
			_hurt_enemy(i, _config.ground.enemy_damage * data.fire_multiplier, BattleEvent.Type.BURNED)
			if not enemies[i].is_alive():
				burned_down += 1
			if outcome != Outcome.ONGOING:
				return
	var burn: float = hero.max_life * _config.ground.hero_life_ratio * hero.fire_multiplier()
	if hero.is_defending:
		burn *= _config.ground.defend_multiplier
	burn = minf(burn, maxf(0.0, hero.life - 1.0))
	if burn > 0.0:
		hero.take_damage(burn)
		_emit(BattleEvent.Type.BURNED, BattleEvent.HERO, BattleEvent.HERO, burn)
	ground.age()
	_announce_floor()


func _first_reachable() -> int:
	return range(enemies.size()).find_custom(can_reach)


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
