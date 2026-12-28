extends GutTest
## O que os generais trouxeram: golpe pela vida do herói, males novos, roubo e pontos fracos.

const Type := BattleEvent.Type

var _potion: ItemData = load("res://data/items/pocao.tres")


## Um inimigo que só repete os golpes dados, na ordem.
func _battle(moves: Array[EnemyMoveData], hero_id: String = "dodo", mode: String = "aventura") -> Battle:
	var enemy := EnemyData.new()
	enemy.id = &"general"
	enemy.life = 9000.0
	enemy.attack = 50.0
	enemy.defense = 20.0
	enemy.is_boss = true
	enemy.moves = moves
	var hero: HeroBattleData = (load("res://data/heroes/%s.tres" % hero_id) as HeroData).battle.duplicate()
	hero.life = 1000.0
	hero.skills = hero.skills + hero.later_skills
	for fusion: FusionData in hero.fusions:
		hero.skills.append(fusion.result)
	var battle := Battle.new(
		hero, {_potion: 3}, [enemy] as Array[EnemyData], load("res://data/modes/%s.tres" % mode),
		load("res://data/combat_config.tres"), RandomNumberGenerator.new()
	)
	battle.purse = 100
	battle.start()
	return battle


func _move(ratio: float, ailment: AilmentData = null) -> EnemyMoveData:
	var move := EnemyMoveData.new()
	move.id = &"golpe"
	move.life_ratio = ratio
	move.ailment = ailment
	return move


func _ailment(turns: int) -> AilmentData:
	var ailment := AilmentData.new()
	ailment.status = &"tonto"
	ailment.turns = turns
	return ailment


## Um turno batendo com o ataque básico.
func _pass_turn(battle: Battle) -> Array[BattleEvent]:
	var events: Array[BattleEvent] = []
	var turn: int = battle.turn
	while battle.turn == turn:
		events.append_array(battle.act(BattleAction.use_skill(battle.hero.data.basic_attack)))
	return events


func _find(events: Array[BattleEvent], type: Type) -> Array[BattleEvent]:
	return events.filter(func(event: BattleEvent) -> bool: return event.type == type)


func _dealt(events: Array[BattleEvent]) -> Array[float]:
	var amounts: Array[float] = []
	for event: BattleEvent in _find(events, Type.DAMAGE):
		if event.source == BattleEvent.HERO:
			amounts.append(event.amount)
	return amounts


func test_blow_takes_an_exact_share_of_life() -> void:
	var battle := _battle([_move(0.15)])
	_pass_turn(battle)
	assert_almost_eq(battle.hero.life, 850.0, 0.01)


func test_defending_cuts_the_share() -> void:
	var battle := _battle([_move(0.4)])
	battle.act(BattleAction.defend())
	battle.act(BattleAction.use_skill(battle.hero.data.basic_attack))
	assert_lt(1000.0 - battle.hero.life, 201.0)


## O aviso tem no máximo duas linhas de 43 letras.
func test_shouts_fit_the_box() -> void:
	for file: String in DirAccess.get_files_at("res://data/enemies"):
		var enemy: EnemyData = load("res://data/enemies/" + file.trim_suffix(".remap"))
		for phase: EnemyPhaseData in enemy.phases:
			assert_lte(phase.announcement.length(), 78, phase.announcement)


func test_mode_changes_the_share() -> void:
	var battle := _battle([_move(0.2)], "dodo", "historia")
	_pass_turn(battle)
	assert_almost_eq(battle.hero.life, 850.0, 0.01)


func test_robber_takes_coins_and_heals() -> void:
	var move := _move(0.1)
	move.coin_ratio = 0.2
	move.heal_per_theft = 0.02
	var battle := _battle([move])
	var events := _pass_turn(battle)
	assert_eq(battle.purse, 80)
	assert_eq(battle.stolen_coins, 20)
	assert_eq(_find(events, Type.COINS_STOLEN)[0].amount, 20.0)
	assert_eq(_find(events, Type.ENEMY_HEALED).size(), 1)


func test_no_coins_no_heal() -> void:
	var move := _move(0.1)
	move.coin_ratio = 0.2
	move.heal_per_theft = 0.02
	var battle := _battle([move])
	battle.purse = 0
	var events := _pass_turn(battle)
	assert_eq(_find(events, Type.COINS_STOLEN).size() + _find(events, Type.ENEMY_HEALED).size(), 0)


func test_defending_holds_the_wallet() -> void:
	var move := _move(0.1)
	move.coin_ratio = 0.2
	var battle := _battle([move])
	battle.act(BattleAction.defend())
	battle.act(BattleAction.use_skill(battle.hero.data.basic_attack))
	assert_eq(battle.purse, 100)


func test_coins_return_only_with_the_victory() -> void:
	var move := _move(0.1)
	move.coin_ratio = 0.2
	var battle := _battle([move])
	_pass_turn(battle)
	var progress := HeroProgress.new(battle.hero.data, load("res://data/campaign_config.tres"))
	progress.coins = 100
	progress.win(battle)
	assert_eq(progress.coins, 100)
	progress.lose(battle)
	assert_eq(progress.coins, 80)


func test_stun_takes_one_turn_and_never_two_in_a_row() -> void:
	var ailment := _ailment(2)
	ailment.skips_turn = true
	var battle := _battle([_move(0.01, ailment)])
	var events := _pass_turn(battle)
	# O turno 2 passou sozinho, e o golpe dele não atordoou de novo.
	assert_eq(_find(events, Type.TURN_LOST).size(), 1)
	assert_eq(battle.turn, 3)
	assert_eq(battle.actions_left, 2)


func test_slowness_takes_one_action_of_the_next_turn() -> void:
	var ailment := _ailment(2)
	ailment.actions_lost = 1
	var battle := _battle([_move(0.01, ailment), _move(0.01)])
	_pass_turn(battle)
	assert_eq(battle.actions_left, 1)
	_pass_turn(battle)
	assert_eq(battle.actions_left, 2)


func test_frost_makes_blows_hurt_more() -> void:
	var ailment := _ailment(3)
	ailment.taken_multiplier = 1.1
	var battle := _battle([_move(0.1, ailment)])
	_pass_turn(battle)
	var before: float = battle.hero.life
	_pass_turn(battle)
	assert_almost_eq(before - battle.hero.life, 110.0, 0.01)


func test_fear_weakens_only_the_next_blow() -> void:
	var ailment := _ailment(3)
	ailment.basic_multiplier = 0.5
	ailment.ends_on_hit = true
	var battle := _battle([_move(0.01, ailment), _move(0.01)])
	var normal: Array[float] = _dealt(_pass_turn(battle))
	var shaken: Array[float] = _dealt(_pass_turn(battle))
	assert_lt(shaken[0], normal[0] * 0.6)
	assert_gt(shaken[1], normal[1] * 0.85)


func test_blunt_saw_does_nothing_but_skills_still_cut() -> void:
	var ailment := _ailment(3)
	ailment.basic_multiplier = 0.0
	ailment.skill_multiplier = 0.8
	var battle := _battle([_move(0.01, ailment), _move(0.01)], "rael")
	_pass_turn(battle)
	var life: float = battle.enemies[0].life
	var events := battle.act(BattleAction.use_skill(battle.hero.data.basic_attack))
	assert_eq(_find(events, Type.BLUNTED).size(), 1)
	assert_eq(battle.enemies[0].life, life)
	var cut: SkillData = load("res://data/skills/corte_serrado.tres")
	battle.act(BattleAction.use_skill(cut))
	assert_lt(battle.enemies[0].life, life)


func test_judgement_punishes_the_carry() -> void:
	var move := _move(0.3)
	move.punished_skill = &"carry"
	move.punished_life_ratio = 0.5
	var battle := _battle([move], "daniel")
	var carry: SkillData = load("res://data/skills/carry.tres")
	battle.hero.gauge = 0
	battle.act(BattleAction.use_skill(carry))
	battle.act(BattleAction.use_skill(battle.hero.data.basic_attack))
	assert_almost_eq(battle.hero.life, 500.0, 0.01)
	var before: float = battle.hero.life
	_pass_turn(battle)
	assert_almost_eq(before - battle.hero.life, 300.0, 0.01)


func test_loan_shark_watches_the_debt() -> void:
	var move := _move(0.3)
	move.punished_gauge = 0.5
	move.punished_life_ratio = 0.45
	for debt: int in [40, 90]:
		var battle := _battle([move], "gustavo")
		battle.hero.gauge = debt
		_pass_turn(battle)
		assert_almost_eq(battle.hero.life, 700.0 if debt == 40 else 550.0, 0.01)


func test_full_debt_waits_for_another_turn() -> void:
	var move := _move(0.3)
	move.punished_gauge = 0.5
	move.punished_life_ratio = 0.45
	var battle := _battle([move, _move(0.01)], "gustavo")
	var loan := BattleAction.use_skill(load("res://data/skills/pega_emprestado.tres"))
	battle.hero.gauge = battle.hero.data.gauge.maximum
	assert_eq(_find(battle.act(loan), Type.LIFE_CHARGED).size(), 0, "é o turno do Venceu Hoje")
	_pass_turn(battle)
	assert_eq(battle.turn, 2)
	battle.hero.gauge = battle.hero.data.gauge.maximum
	assert_eq(_find(battle.act(loan), Type.LIFE_CHARGED).size(), 1)


func test_third_party_cartridge_empties_the_fullest_ink() -> void:
	var move := _move(0.01)
	move.empties_ink = true
	var battle := _battle([move], "anderson")
	battle.hero.inks = [1, 3, 2]
	battle.act(BattleAction.use_item(_potion))
	battle.act(BattleAction.use_item(_potion))
	assert_eq(battle.hero.inks, [1, 0, 2] as Array[int])
