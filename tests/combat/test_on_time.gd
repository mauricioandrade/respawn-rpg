extends GutTest
## No Ponto: a batalha para em cada golpe, e o aperto na hora muda só aquele golpe.

const Type := BattleEvent.Type
const HEROES: Array[StringName] = [&"dodo", &"binga", &"daniel", &"gustavo", &"serginho", &"rael", &"mauricio", &"anderson", &"pedro"]
const FIGHTS: int = 12
const MAX_TURNS: int = 30

var _config: CombatConfig
var _mode: ModeData = load("res://data/modes/aventura.tres")
var _potion: ItemData = load("res://data/items/pocao.tres")


func before_each() -> void:
	_config = (load("res://data/combat_config.tres") as CombatConfig).duplicate()
	_config.min_variation = 1.0
	_config.max_variation = 1.0


func _enemy(life: float = 500.0) -> EnemyData:
	var move := EnemyMoveData.new()
	move.id = &"golpe"
	move.power = 20.0
	var enemy := EnemyData.new()
	enemy.life = life
	enemy.attack = 10.0
	enemy.defense = 10.0
	enemy.moves = [move]
	return enemy


func _battle(hero_id: StringName, enemies: Array[EnemyData], waits: bool = true, random_seed: int = 1) -> Battle:
	var rng := RandomNumberGenerator.new()
	rng.seed = random_seed
	var hero: HeroBattleData = (load("res://data/heroes/%s.tres" % hero_id) as HeroData).battle.duplicate()
	hero.skills = hero.skills + hero.later_skills
	for fusion: FusionData in hero.fusions:
		hero.skills.append(fusion.result)
	var battle := Battle.new(hero, {_potion: 3}, enemies, _mode, _config, rng)
	battle.waits_for_press = waits
	return battle


func _attack(battle: Battle) -> BattleAction:
	return BattleAction.use_skill(battle.hero.data.basic_attack)


func _damage(events: Array[BattleEvent]) -> Array[float]:
	var found: Array[float] = []
	for event: BattleEvent in events:
		if event.type == Type.DAMAGE:
			found.append(event.amount)
	return found


func test_hero_blow_waits_right_after_its_action() -> void:
	var battle: Battle = _battle(&"dodo", [_enemy()])
	battle.start()
	var events: Array[BattleEvent] = battle.act(_attack(battle))
	assert_true(battle.is_waiting)
	assert_eq(events[-1].type, Type.ACTION)
	assert_eq(_damage(events).size(), 0, "o dano só vem depois do aperto")
	events = battle.resume(false)
	assert_false(battle.is_waiting)
	assert_eq(_damage(events).size(), 1)


func test_press_on_time_changes_only_that_blow() -> void:
	var dealt: Array[float] = []
	for is_on_time: bool in [false, true]:
		var battle: Battle = _battle(&"dodo", [_enemy()])
		battle.start()
		battle.act(_attack(battle))
		dealt.append(_damage(battle.resume(is_on_time))[0])
		battle.act(_attack(battle))
		dealt.append(_damage(battle.resume(false))[0])
	assert_almost_eq(dealt[2], dealt[0] * _config.on_time_attack, 0.01)
	assert_almost_eq(dealt[3], dealt[1], 0.01, "o golpe seguinte volta ao normal")


func test_enemy_blows_wait_one_at_a_time() -> void:
	var battle: Battle = _battle(&"dodo", [_enemy(), _enemy()])
	battle.start()
	battle.act(BattleAction.defend())
	assert_false(battle.is_waiting, "defender não pede aperto")
	battle.act(BattleAction.defend())
	assert_true(battle.is_waiting)
	var first: Array[BattleEvent] = battle.resume(true)
	assert_true(battle.is_waiting, "o segundo inimigo também espera")
	assert_eq(first[-1].type, Type.ACTION)
	var second: Array[BattleEvent] = battle.resume(false)
	assert_false(battle.is_waiting)
	assert_eq(battle.turn, 2)
	assert_almost_eq(_damage(first)[0], _damage(second)[0] * _config.on_time_defense, 0.01)


func test_nothing_else_happens_while_waiting() -> void:
	var battle: Battle = _battle(&"dodo", [_enemy()])
	battle.start()
	battle.act(_attack(battle))
	assert_eq(battle.act(_attack(battle)).size(), 0)
	assert_push_error("Ação inválida na batalha.")
	battle.resume(false)
	assert_eq(battle.resume(true).size(), 0)
	assert_push_error("Nenhum golpe espera o botão.")


func test_heal_and_item_do_not_ask() -> void:
	var battle: Battle = _battle(&"dodo", [_enemy()])
	battle.start()
	battle.hero.life = 10.0
	battle.act(BattleAction.use_item(_potion))
	assert_false(battle.is_waiting)


## A carta pede o aperto quando sai, e só uma vez por ação.
func test_cards_ask_once_per_action() -> void:
	var battle: Battle = _battle(&"pedro", [_enemy(5000.0)])
	for skill: SkillData in battle.hero.data.skills + [battle.hero.data.basic_attack]:
		if skill.card_use != SkillData.CardUse.PLAY_HAND:
			continue
		battle.start()
		battle.hero.magic = 99.0
		var events: Array[BattleEvent] = battle.act(BattleAction.use_skill(skill))
		assert_true(battle.is_waiting)
		assert_eq(events[-1].type, Type.CARD_PLAYED)
		battle.resume(true)
		assert_false(battle.is_waiting)
		return
	fail_test("faltou a habilidade que joga a mão toda")


## Sem aperto, a luta inteira sai igual à de quem desligou, evento por evento.
func test_without_press_nothing_changes() -> void:
	_config = load("res://data/combat_config.tres")
	var groups: Array[Array] = [["javali_de_musgo"], ["corvo_ladrao", "gosma_de_musgo"], ["lobo_cinzento", "lobo_cinzento"]]
	for id: StringName in HEROES:
		var group: Array[EnemyData] = []
		for fight: int in FIGHTS:
			group.clear()
			var names: Array = groups[fight % groups.size()].duplicate()
			if fight % 4 == 3:
				names = ["rei_%s" % id]
			for enemy: String in names:
				group.append(load("res://data/enemies/%s.tres" % enemy) as EnemyData)
			var plain: PackedStringArray = _play(_battle(id, group, false, 50 + fight), fight)
			var waiting: PackedStringArray = _play(_battle(id, group, true, 50 + fight), fight)
			assert_gt(plain.size(), 10)
			assert_eq("\n".join(waiting), "\n".join(plain), "%s, luta %d" % [id, fight])


func _play(battle: Battle, random_seed: int) -> PackedStringArray:
	var choices := RandomNumberGenerator.new()
	choices.seed = random_seed
	var events: Array[BattleEvent] = battle.start()
	while battle.is_waiting:
		events.append_array(battle.resume(false))
	while battle.outcome == Battle.Outcome.ONGOING and battle.turn <= MAX_TURNS:
		var options: Array[BattleAction] = battle.valid_actions()
		events.append_array(battle.act(options[choices.randi_range(0, options.size() - 1)]))
		while battle.is_waiting:
			events.append_array(battle.resume(false))
	var lines := PackedStringArray()
	for event: BattleEvent in events:
		lines.append("%s %s %s %.4f %s" % [event.type, event.source, event.target, event.amount, event.key])
	lines.append("%s %.4f %.4f %d" % [battle.outcome, battle.hero.life, battle.hero.magic, battle.turn])
	return lines


## A tela abre o anel no último evento antes da pausa, mesmo quando o golpe quebra a barreira.
func test_pause_always_comes_right_after_the_blow() -> void:
	var breaker: EnemyData = _enemy(5000.0)
	breaker.moves[0].breaks_barrier = true
	breaker.moves[0].power = 1.0
	var has_broken: bool = false
	for id: StringName in HEROES:
		var battle: Battle = _battle(id, [breaker], true, 3)
		var choices := RandomNumberGenerator.new()
		choices.seed = 5
		var events: Array[BattleEvent] = battle.start()
		while battle.outcome == Battle.Outcome.ONGOING and battle.turn <= MAX_TURNS:
			battle.hero.magic = 99.0
			var options: Array[BattleAction] = battle.valid_actions().filter(
				func(action: BattleAction) -> bool: return action.kind != BattleAction.Kind.FLEE
			)
			events = battle.act(options[choices.randi_range(0, options.size() - 1)])
			while battle.is_waiting:
				assert_has([Type.ACTION, Type.CARD_PLAYED, Type.RICOCHET], events[-1].type, String(id))
				events = battle.resume(true)
				has_broken = has_broken or events[0].type == Type.BARRIER_ENDED
	assert_true(has_broken, "nenhuma barreira foi quebrada")


## Acertar o botão poupa vida e não diminui o que o herói devolve.
func test_press_does_not_weaken_the_returned_blow() -> void:
	var compared: int = 0
	for id: StringName in HEROES:
		for skill: SkillData in _battle(id, [_enemy(5000.0)]).hero.data.skills:
			var taken: Array[float] = []
			var returned: Array[float] = []
			for is_on_time: bool in [false, true]:
				var battle: Battle = _battle(id, [_enemy(5000.0)])
				battle.start()
				battle.hero.magic = 99.0
				var action := BattleAction.use_skill(skill)
				if not battle.is_valid(action):
					break
				battle.act(action)
				while battle.is_waiting:
					battle.resume(false)
				if battle.actions_left <= 0 or battle.turn > 1:
					break
				battle.act(BattleAction.defend())
				var events: Array[BattleEvent] = []
				if battle.is_waiting:
					events = battle.resume(is_on_time)
				taken.append(0.0)
				returned.append(0.0)
				for event: BattleEvent in events:
					if event.type == Type.DAMAGE and event.target == BattleEvent.HERO:
						taken[-1] += event.amount
					elif event.type == Type.PUNISHED:
						returned[-1] += event.amount
			if returned.size() < 2 or returned[0] <= 0.0:
				continue
			compared += 1
			assert_lt(taken[1], taken[0], skill.id)
			assert_almost_eq(returned[1], returned[0], 0.01, skill.id)
	assert_gt(compared, 2, "faltaram habilidades que devolvem")
