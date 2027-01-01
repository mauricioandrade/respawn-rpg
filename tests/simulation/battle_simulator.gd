class_name BattleSimulator
extends RefCounted
## Versão em GDScript de tools/simular_combate.py, usando as regras de verdade de core/.
## O jogador simulado é razoável, mas faz uma ação aleatória em uma de cada quatro.

const MISTAKE_CHANCE: float = 0.25
const MAX_TURNS: int = 40
const LOW_LIFE: float = 0.42
const HIGH_TILT: int = 75
const SOAKED: StringName = &"encharcado"
const TAGGED: StringName = &"etiquetado"

## Se run_path gasta os pontos da árvore a cada nível. Um terço das campanhas segue cada ramo.
var uses_tree: bool = false
## Quantos golpes ele acerta No Ponto, de 0 a 1. Em 0, é quem desligou.
var press_chance: float = 0.0

var _config: CombatConfig = load("res://data/combat_config.tres")
var _potion: ItemData = load("res://data/items/pocao.tres")
var _campaign: CampaignConfig = load("res://data/campaign_config.tres")
var _strategies: Dictionary[StringName, Callable] = {
	&"dodo": _play_dodo,
	&"binga": _play_binga,
	&"daniel": _play_daniel,
	&"gustavo": _play_gustavo,
	&"serginho": _play_serginho,
	&"rael": _play_rael,
	&"mauricio": _play_mauricio,
	&"anderson": _play_anderson,
	&"pedro": _play_pedro,
}


## Devolve x = vitórias em porcentagem, y = média de turnos das vitórias
## e z = porcentagem média da vida perdida nas vitórias.
## extras: o que mais ele leva na bolsa além das poções.
func run(
	hero: HeroData, mode: ModeData, enemies: Array[EnemyData], potions: int, fights: int, random_seed: int,
	extras: Dictionary[ItemData, int] = {}
) -> Vector3:
	var rng := RandomNumberGenerator.new()
	rng.seed = random_seed
	var wins: int = 0
	var turns: int = 0
	var lost: float = 0.0
	var bag: Dictionary[ItemData, int] = {_potion: potions}
	bag.merge(extras)
	for i: int in fights:
		var battle := Battle.new(hero.battle, bag, enemies, mode, _config, rng)
		_fight(battle, _strategies[hero.id], rng)
		if battle.outcome == Battle.Outcome.VICTORY:
			wins += 1
			turns += battle.turn
			lost += battle.hero.missing_life_ratio()
	return Vector3(100.0 * wins / fights, float(turns) / maxi(1, wins), 100.0 * lost / maxi(1, wins))


## Joga as batalhas em ordem, com vida, magia, poções e nível passando de uma para a outra.
## Devolve um Vector4 por batalha: x = quantos por cento chegaram e venceram, y = turnos,
## z = porcentagem da vida perdida e w = nível médio ao entrar.
## start: como ele chega à região. Sem ele, é o começo da campanha.
## camps: antes de quais lutas ele passa pela fogueira.
## lessons: habilidades que ele aprende depois da luta lesson_step, já levando build para as seguintes.
func run_path(
	hero: HeroData, mode: ModeData, path: Array[Array], fights: int, random_seed: int,
	start: ProgressSnapshot = null, lessons: Array[SkillData] = [], lesson_step: int = -1, build: Array[StringName] = [],
	camps: Array[int] = [path.size() - 3, path.size() - 1]
) -> Array[Vector4]:
	var rng := RandomNumberGenerator.new()
	rng.seed = random_seed
	var totals: Array[Vector4] = []
	totals.resize(path.size())
	for i: int in fights:
		var progress := HeroProgress.new(hero.battle, _campaign)
		if start != null:
			progress.restore(start)
		if uses_tree:
			grow_tree(progress, i)
		for step: int in path.size():
			var enemies: Array[EnemyData] = []
			enemies.assign(path[step])
			# Sem camps, o acampamento fica depois da quarta luta, e dá para voltar a ele antes do chefe.
			# O jogador compra poções até ter três, se as moedas derem.
			if step in camps:
				progress.recover(mode.camp_heal_ratio)
				while progress.items[_potion] < 3 and progress.can_buy(_potion):
					progress.buy(_potion)
			var level: int = progress.level
			var before: float = progress.life
			var battle := Battle.new(progress.stats, progress.items, enemies, mode, _config, rng)
			battle.hero.enter_with(progress.life, progress.magic)
			battle.purse = progress.coins
			_fight(battle, _strategies[hero.id], rng)
			if battle.outcome != Battle.Outcome.VICTORY:
				break
			var lost: float = 100.0 * (before - battle.hero.life) / battle.hero.max_life
			totals[step] += Vector4(1.0, battle.turn, lost, level)
			progress.win(battle)
			if step == lesson_step:
				for lesson: SkillData in lessons:
					progress.learn(lesson)
				_equip(progress, build)
			if uses_tree:
				grow_tree(progress, i)
	for step: int in path.size():
		var wins: float = maxf(1.0, totals[step].x)
		totals[step] = Vector4(100.0 * totals[step].x / fights, totals[step].y / wins, totals[step].z / wins, totals[step].w / wins)
	return totals


## Acende o ramo escolhido até onde der, e o que sobrar nos seguintes, como quem quer uma Maestria.
static func grow_tree(progress: HeroProgress, branch: int) -> void:
	var branches: Array[TreeBranchData] = progress.tree.branches()
	for i: int in branches.size():
		while progress.tree.can_light(branches[(branch + i) % branches.size()]):
			progress.tree.light(branches[(branch + i) % branches.size()])


## Para as lutas avulsas: aprende tudo, acende a árvore e devolve as habilidades já melhoradas.
static func equip_with_tree(progress: HeroProgress, hero: HeroData, build: Array, branch: int) -> Array[SkillData]:
	for skill: SkillData in hero.battle.later_skills:
		progress.learn(skill)
	for fusion: FusionData in hero.battle.fusions:
		progress.learn(fusion.result)
	grow_tree(progress, branch)
	var equipped: Array[SkillData] = []
	for skill: StringName in build:
		equipped.append(progress.tree.improved(load("res://data/skills/%s.tres" % skill)))
	return equipped


func _equip(progress: HeroProgress, build: Array[StringName]) -> void:
	for skill: SkillData in progress.known_skills():
		if progress.is_equipped(skill) and skill.id not in build:
			progress.toggle(skill)
	for skill: SkillData in progress.known_skills():
		if skill.id in build and not progress.is_equipped(skill):
			progress.toggle(skill)


func _fight(battle: Battle, strategy: Callable, rng: RandomNumberGenerator) -> void:
	# Sorteio à parte, para o aperto não mudar o resto da luta.
	var hand := RandomNumberGenerator.new()
	hand.seed = hash(rng.state)
	battle.waits_for_press = press_chance > 0.0
	battle.start()
	while battle.outcome == Battle.Outcome.ONGOING and battle.turn <= MAX_TURNS:
		var action: BattleAction
		if rng.randf() < MISTAKE_CHANCE:
			var options: Array[BattleAction] = battle.valid_actions()
			action = options[rng.randi_range(0, options.size() - 1)]
		elif (
			battle.hero.life < battle.hero.max_life * LOW_LIFE
			and battle.is_valid(BattleAction.use_item(_potion))
		):
			action = BattleAction.use_item(_potion)
		elif _handy_item(battle) != null:
			action = _handy_item(battle)
		elif _should_light(battle):
			action = _lighter(battle)
		elif _expects_heavy_hit(battle) and _blocker(battle) != null:
			action = BattleAction.use_skill(_blocker(battle), _target(battle))
		elif _expects_heavy_hit(battle) and not battle.hero.is_defending and battle.hero.evasion <= 0.0:
			action = _shelter(battle)
		else:
			var skill: SkillData = strategy.call(battle)
			if battle.has_ban(EnemyPhaseData.Ban.SKILLS):
				skill = battle.hero.data.basic_attack
			action = BattleAction.use_skill(skill, _target(battle), _best_card(battle, skill))
		if not battle.is_valid(action):
			var attack: SkillData = battle.hero.data.basic_attack
			action = BattleAction.use_skill(attack, _target(battle), _best_card(battle, attack))
		# Com todos no fundo do óleo, sobra se proteger.
		if not battle.is_valid(action):
			action = BattleAction.defend()
		battle.act(action)
		while battle.is_waiting:
			battle.resume(hand.randf() < press_chance)


# O que a loja vende além da poção, cada um na hora dele. null: não é hora de nenhum.
func _handy_item(battle: Battle) -> BattleAction:
	for item: ItemData in battle.items:
		var action := BattleAction.use_item(item, _target(battle))
		if item == _potion or not battle.is_valid(action):
			continue
		# No último turno do mal, não vale a ação.
		if item.clears_ailments and battle.hero.ailments.any(func(active: ActiveAilment) -> bool: return active.turns_left > 1):
			return action
		if item.magic_ratio > 0.0 and battle.hero.magic < battle.hero.data.magic * (1.0 - item.magic_ratio):
			return action
		if item.breaks_spell and battle.enemies[_target(battle)].concentration > 0.0:
			return action
	return null


# Com alguém no fundo ou de casco duro, o óleo é a chance. Quem vai mergulhar ou gosta de fogo faz esperar.
func _should_light(battle: Battle) -> bool:
	if not battle.ground.has_oil():
		return false
	var alive: Array[BattleEnemy] = battle.enemies.filter(func(enemy: BattleEnemy) -> bool: return enemy.is_alive())
	if alive.any(func(enemy: BattleEnemy) -> bool: return enemy.is_submerged):
		return true
	if alive.any(func(enemy: BattleEnemy) -> bool: return enemy.data.is_boss or enemy.data.fire_heal_ratio > 0.0):
		return false
	return alive.any(func(enemy: BattleEnemy) -> bool: return enemy.data.shell_breaker != &"" and enemy.broken_turns_left == 0)


## Habilidade de fogo que alcance o alvo; sem nenhuma, gasta a ação para acender.
func _lighter(battle: Battle) -> BattleAction:
	for skill: SkillData in _ways_to_use(battle):
		if skill.floor_effect == FloorData.Effect.LIGHT and skill.power > 0.0 and _usable(battle, skill.id) != null:
			return BattleAction.use_skill(skill, _target(battle))
	return BattleAction.light()


func _expects_heavy_hit(battle: Battle) -> bool:
	return battle.enemies.any(
		func(enemy: BattleEnemy) -> bool:
			return enemy.is_alive() and enemy.intent().is_heavy and not _can_break(battle, enemy)
	)


# Com as ações que restam, bater basta para a magia falhar?
func _can_break(battle: Battle, enemy: BattleEnemy) -> bool:
	if enemy.concentration <= 0.0:
		return false
	var hero: BattleHero = battle.hero
	var power: float = hero.data.basic_attack.power if hero.hand == null else hero.data.card_skill(hero.hand.at(0)).power
	var hit: float = power * hero.attack() / (hero.attack() + enemy.defense())
	return enemy.concentration <= hit * battle.actions_left


# Quem está preparando magia; senão, o primeiro ainda de pé.
func _target(battle: Battle) -> int:
	var caster: int = battle.enemies.find_custom(
		func(enemy: BattleEnemy) -> bool: return enemy.is_alive() and enemy.concentration > 0.0 and enemy.can_be_blocked()
	)
	if caster >= 0:
		return caster
	var reachable: int = range(battle.enemies.size()).find_custom(battle.can_reach)
	return reachable if reachable >= 0 else battle.enemies.find_custom(func(enemy: BattleEnemy) -> bool: return enemy.is_alive())


## A habilidade, se ele está levando e dá para usar agora no alvo.
func _usable(battle: Battle, id: StringName) -> SkillData:
	for skill: SkillData in _ways_to_use(battle):
		if skill.floor_effect == FloorData.Effect.LIGHT and _fire_would_spoil(battle):
			continue
		if skill.id == id and battle.is_valid(BattleAction.use_skill(skill, _target(battle))):
			return skill
	return null


# Acender logo antes do mergulho perde a chance de deixar o chefe tonto.
func _fire_would_spoil(battle: Battle) -> bool:
	return battle.ground.has_oil() and battle.enemies.any(
		func(enemy: BattleEnemy) -> bool: return enemy.is_alive() and enemy.intent().dives
	)


func _ways_to_use(battle: Battle) -> Array[SkillData]:
	var ways: Array[SkillData] = []
	for skill: SkillData in battle.hero.data.skills:
		if skill.variants.is_empty():
			ways.append(skill)
		else:
			ways.append_array(skill.variants)
	return ways


## A carta que rende mais agora, contando as combinações.
func _best_card(battle: Battle, skill: SkillData) -> int:
	if not skill.needs_card():
		return 0
	var hand: CardHand = battle.hero.hand
	var best: int = 0
	var best_score: float = -1.0
	var first: int = 0 if skill.card_use == SkillData.CardUse.PLAY_WITH_SLEEVE else CardHand.SLEEVE
	for place: int in range(first, hand.cards.size()):
		if not hand.has(place):
			continue
		var score: float = _card_score(battle, hand.at(place))
		if score > best_score:
			best = place
			best_score = score
	return best


func _card_score(battle: Battle, card: CardData) -> float:
	var hand: CardHand = battle.hero.hand
	var enemy: BattleEnemy = battle.enemies[_target(battle)]
	var alive: int = battle.enemies.filter(func(other: BattleEnemy) -> bool: return other.is_alive()).size()
	var blow: SkillData = battle.hero.data.card_skill(card)
	var score: float = blow.power
	match hand.combo_with(card):
		CardHand.Combo.ALL_SAME:
			score *= battle.hero.data.deck.same_multiplier
		CardHand.Combo.ALL_DIFFERENT:
			score *= alive
		CardHand.Combo.NONE:
			# Repetir a cor aproxima a trinca.
			if card in hand.sequence():
				score += 8.0
	if blow.curse != null and not enemy.has_curse(blow.curse.status):
		score += 25.0 if enemy.intent().is_heavy else 8.0
	if battle.hero.data.magic - battle.hero.magic >= blow.magic_restored:
		score += blow.magic_restored * 2.0
	return score


## Algo que impeça o golpe forte já anunciado, em vez de só defender.
func _blocker(battle: Battle) -> SkillData:
	if not battle.enemies[_target(battle)].intent().is_heavy:
		return null
	for skill: SkillData in battle.hero.data.skills:
		var weakens: bool = (
			skill.curse != null and skill.curse.returned_damage > 0.0
			and not battle.enemies[_target(battle)].has_curse(skill.curse.status)
		)
		if (weakens or skill.intent_effect != SkillData.IntentEffect.NONE) and _usable(battle, skill.id) != null:
			return skill
	return null


## Defende, ou se esconde quando isso protege pelo menos o mesmo tanto.
func _shelter(battle: Battle) -> BattleAction:
	# Escapar de tudo é uma vez só: fica para o golpe forte.
	for skill: SkillData in battle.hero.data.skills:
		if skill.evasion >= 1.0 and _usable(battle, skill.id) != null:
			return BattleAction.use_skill(skill)
	for skill: SkillData in battle.hero.data.skills:
		if skill.evasion > 0.0 and skill.evasion < 1.0:
			var stock: int = mini(battle.hero.gauge + skill.gauge_gain, battle.hero.data.gauge.maximum)
			if 1.0 - skill.evasion - skill.evasion_per_gauge * stock <= _config.defend_multiplier:
				return BattleAction.use_skill(skill)
	return BattleAction.defend()


# A primeira da lista que der para usar; sem nenhuma, o ataque simples.
func _first_usable(battle: Battle, ids: Array[StringName]) -> SkillData:
	for id: StringName in ids:
		var skill: SkillData = _usable(battle, id)
		if skill != null:
			return skill
	return battle.hero.data.basic_attack


func _play_dodo(battle: Battle) -> SkillData:
	# De graça por dois turnos: entra com o alvo já ferido e as duas ações do turno na mão.
	if _is_tough(battle) and battle.actions_left > 1 and battle.enemies[_target(battle)].missing_life_ratio() > 0.35:
		if battle.hero.gauge < 3 and _usable(battle, &"professor_titular") != null:
			return _usable(battle, &"professor_titular")
	if battle.hero.gauge >= 4 and battle.hero.missing_life_ratio() > 0.2 and _usable(battle, &"recuperacao") != null:
		return _usable(battle, &"recuperacao")
	# Só compensa com a barra cheia e quando a cura toda cabe.
	if battle.hero.gauge >= 4 and battle.hero.missing_life_ratio() > 0.35 and _usable(battle, &"recreio") != null:
		return _usable(battle, &"recreio")
	if battle.hero.barrier == null and (_is_tough(battle) or _alive(battle) > 1) and _usable(battle, &"dever_de_casa") != null:
		return _usable(battle, &"dever_de_casa")
	# Defender rende Autoridade, então o livro fica para quando ela já está alta ou o golpe vem forte.
	if _expects_heavy_hit(battle) and battle.hero.barrier == null and _usable(battle, &"livro_aberto") != null:
		return _usable(battle, &"livro_aberto")
	# O Reprovado só compensa a espera em quem já está ferido.
	var enemy: BattleEnemy = battle.enemies[_target(battle)]
	if enemy.concentration <= 0.0 and enemy.missing_life_ratio() > 0.35 and _usable(battle, &"conselho_de_classe") != null:
		return _usable(battle, &"conselho_de_classe")
	if _alive(battle) > 1 or enemy.concentration > 0.0 or enemy.missing_life_ratio() < 0.6:
		return _first_usable(battle, [&"prova_surpresa", &"reprovado", &"expulso_de_sala"])
	return _first_usable(battle, [&"conselho_de_classe", &"reprovado", &"expulso_de_sala"])


# Luta em que vale gastar a habilidade de uma vez só.
func _is_tough(battle: Battle) -> bool:
	return battle.enemies[_target(battle)].life > 100.0


func _alive(battle: Battle) -> int:
	return battle.enemies.filter(func(enemy: BattleEnemy) -> bool: return enemy.is_alive()).size()


func _play_binga(battle: Battle) -> SkillData:
	var alive: Array[BattleEnemy] = battle.enemies.filter(func(enemy: BattleEnemy) -> bool: return enemy.is_alive())
	var is_group: bool = alive.size() > 1
	var is_soaked: bool = SOAKED in battle.enemies[_target(battle)].statuses
	var bolts: Array[StringName] = [&"faisca", &"curto_circuito"]
	var water: Array[StringName] = [&"jato", &"poca", &"vazamento"]
	var is_long: bool = is_group or battle.enemies[_target(battle)].life > 100.0
	var is_washed: bool = alive.any(func(enemy: BattleEnemy) -> bool: return enemy.intent().breaks_barrier)
	for barrier: StringName in [&"ducha_gratis", &"barreira_de_calor"]:
		# Golpe que derruba barreira vindo aí: melhor guardar a magia.
		if is_long and battle.hero.barrier == null and not is_washed and _usable(battle, barrier) != null:
			return _usable(battle, barrier)
	if is_group and _usable(battle, &"maco_inteiro") != null:
		return _usable(battle, &"maco_inteiro")
	# A bituca queima sozinha enquanto ele molha o alvo de novo.
	if battle.enemies[_target(battle)].life > 80.0 and _usable(battle, &"bituca_acesa") != null:
		return _usable(battle, &"bituca_acesa")
	# Gasta tudo, então só compensa com a magia quase cheia.
	var is_full: bool = battle.hero.magic >= battle.hero.data.magic * 0.8
	if is_soaked and _is_tough(battle) and is_full and _usable(battle, &"completa_ai") != null:
		return _usable(battle, &"completa_ai")
	if is_soaked and _usable(battle, &"tanque_cheio") != null:
		return _usable(battle, &"tanque_cheio")
	if is_group:
		bolts.reverse()
		water.reverse()
	var skill: SkillData = _first_usable(battle, bolts)
	# O Tanque Cheio só acende em quem já está molhado: com magia para ele, vale molhar antes.
	var saves_for_tank: bool = _ways_to_use(battle).any(
		func(way: SkillData) -> bool: return way.required_status != &"" and battle.hero.can_pay(way)
	)
	if skill == battle.hero.data.basic_attack and saves_for_tank and not is_soaked:
		return _first_usable(battle, water)
	if skill == battle.hero.data.basic_attack:
		return _first_usable(battle, [&"reabastecer"])
	return skill if is_soaked else _first_usable(battle, water)


func _play_gustavo(battle: Battle) -> SkillData:
	var hero: BattleHero = battle.hero
	if hero.aim() == BattleHero.Aim.STRONG:
		return hero.data.basic_attack
	if (_alive(battle) > 1 or _is_tough(battle)) and _usable(battle, &"flecha_perdida") != null:
		return _usable(battle, &"flecha_perdida")
	if hero.barrier == null and hero.gauge <= 45 and battle.enemies[_target(battle)].life > 60.0 and _usable(battle, &"o_fiador_fugiu") != null:
		return _usable(battle, &"o_fiador_fugiu")
	# O fiador entra enquanto a conta aguenta mais uns golpes.
	if hero.barrier == null and hero.gauge <= 50 and battle.enemies[_target(battle)].life > 60.0 and _usable(battle, &"fiador") != null:
		return _usable(battle, &"fiador")
	# De graça só compensa quando a magia acabou e a conta aguenta.
	var is_broke: bool = hero.data.skills.any(func(skill: SkillData) -> bool: return skill.magic_cost > hero.magic)
	if is_broke and hero.gauge + 30 < hero.data.gauge.maximum and _usable(battle, &"fiado") != null:
		return _usable(battle, &"fiado")
	for pix: StringName in [&"rolar_a_divida", &"nome_limpo", &"passa_o_pix"]:
		if hero.gauge >= 60 and _usable(battle, pix) != null:
			return _usable(battle, pix)
	# Só pega emprestado enquanto a conta não estoura.
	if hero.gauge + 50 < hero.data.gauge.maximum and _usable(battle, &"calote_geral") != null:
		return _usable(battle, &"calote_geral")
	if battle.enemies.filter(func(enemy: BattleEnemy) -> bool: return enemy.is_alive()).size() > 1:
		return _first_usable(battle, [&"trem_desgovernado"])
	if hero.gauge + 35 < hero.data.gauge.maximum:
		return _first_usable(battle, [&"pega_emprestado"])
	return hero.data.basic_attack if hero.aim() == BattleHero.Aim.STRAIGHT else _first_usable(battle, [&"agora_vai"])


func _play_serginho(battle: Battle) -> SkillData:
	var hero: BattleHero = battle.hero
	var is_tagged: bool = TAGGED in battle.enemies[_target(battle)].statuses
	# Em luta longa, as latas rendem mais tirando a vez do inimigo do que no arremesso.
	if battle.enemies[_target(battle)].life > 60.0 and _usable(battle, &"vencido") != null:
		return _usable(battle, &"vencido")
	if hero.gauge <= 1 and battle.enemies[_target(battle)].life > 60.0 and _usable(battle, &"reposicao") != null:
		return _usable(battle, &"reposicao")
	var enemy: BattleEnemy = battle.enemies[_target(battle)]
	if hero.gauge >= hero.data.gauge.maximum - 2 and not enemy.has_curse(&"congelado") and _usable(battle, &"black_friday") != null:
		return _usable(battle, &"black_friday")
	if hero.gauge >= 2 and enemy.life > 40.0 and not enemy.has_curse(&"envenenado") and _usable(battle, &"lote_vencido") != null:
		return _usable(battle, &"lote_vencido")
	# No começo do turno, para pegar os três golpes que vêm em seguida.
	if battle.actions_left > 1 and enemy.life > 60.0 and not enemy.has_curse(&"congelado") and _usable(battle, &"preco_congelado") != null:
		return _usable(battle, &"preco_congelado")
	# Os três cortes rendem mais com o alvo marcado, e o primeiro já gasta a marca.
	if _alive(battle) == 1 and _usable(battle, &"leve_3_pague_2") != null:
		return _usable(battle, &"leve_3_pague_2")
	var piles: Array[StringName] = [&"queima_de_estoque", &"pilha_de_refri"]
	var has_pile: bool = _first_usable(battle, piles) != hero.data.basic_attack
	# Pilha quase cheia cai em alvo marcado; sem ela, a marca serve para os cortes.
	var is_ready: bool = has_pile and hero.gauge >= hero.data.gauge.maximum - 1
	if is_ready and (is_tagged or _usable(battle, &"etiqueta") == null):
		return _first_usable(battle, piles)
	if not is_tagged and (is_ready or not has_pile):
		return _first_usable(battle, [&"etiqueta"])
	return hero.data.basic_attack


func _play_rael(battle: Battle) -> SkillData:
	var hero: BattleHero = battle.hero
	var enemy: BattleEnemy = battle.enemies[_target(battle)]
	var finishers: Array[StringName] = [&"corte_final", &"pe_na_bunda"]
	if _is_tough(battle) and enemy.marks <= 1 and enemy.intent().is_heavy and _usable(battle, &"deu_match") != null:
		return _usable(battle, &"deu_match")
	if battle.enemies.filter(func(other: BattleEnemy) -> bool: return other.marks > 0).size() > 1:
		finishers.reverse()
	# No golpe forte, já defendido, o fora ainda corta o resto pela metade.
	if enemy.intent().is_heavy and not enemy.has_curse(&"distraido") and _usable(battle, &"cantada") != null:
		return _usable(battle, &"cantada")
	if enemy.marks >= 3 and enemy.life > 60.0 and not enemy.has_curse(&"ferida_aberta") and _usable(battle, &"ferida_aberta") != null:
		return _usable(battle, &"ferida_aberta")
	if enemy.marks >= 2 and enemy.life > 60.0 and not enemy.has_curse(&"textao") and _usable(battle, &"textao") != null:
		return _usable(battle, &"textao")
	if hero.gauge >= 2 and enemy.marks <= 2 and _usable(battle, &"churrasco_de_domingo") != null:
		return _usable(battle, &"churrasco_de_domingo")
	if enemy.marks >= hero.data.marks.maximum - 1:
		return _first_usable(battle, finishers)
	var has_flames: bool = battle.ground.is_burning() or battle.ground.has_oil()
	if has_flames and enemy.marks <= 2 and _usable(battle, &"serra_quente") != null:
		return _usable(battle, &"serra_quente")
	for ballad: StringName in [&"sofrencia", &"coracao_partido"]:
		if hero.missing_life_ratio() > 0.35 and _usable(battle, ballad) != null:
			return _usable(battle, ballad)
	if hero.gauge >= 2:
		return _first_usable(battle, [&"corte_serrado"])
	# Só acelera de uma vez se der para aproveitar com a outra ação deste turno.
	if hero.gauge == 0 and battle.actions_left > 1:
		return _first_usable(battle, [&"puxar_a_corda"])
	return hero.data.basic_attack


func _play_mauricio(battle: Battle) -> SkillData:
	var enemy: BattleEnemy = battle.enemies[_target(battle)]
	if battle.hero.missing_life_ratio() > 0.35 and _usable(battle, &"habeas_corpus") != null:
		return _usable(battle, &"habeas_corpus")
	if (battle.hero.missing_life_ratio() > 0.3 or _alive(battle) > 1) and not enemy.has_curse(&"intimado") and _usable(battle, &"liminar") != null:
		return _usable(battle, &"liminar")
	if enemy.marks <= 3 and _is_tough(battle) and battle.hero.magic >= 10 and _usable(battle, &"pena_perpetua") != null:
		return _usable(battle, &"pena_perpetua")
	if _usable(battle, &"pena_maxima") != null:
		return _usable(battle, &"pena_maxima")
	# Com a Pena Máxima na mão, compensa esperar os dez anos e guardar a magia dela.
	var place: int = battle.hero.data.skills.find_custom(func(skill: SkillData) -> bool: return skill.marks_needed > 0)
	var waits: bool = place >= 0 and enemy.life >= 40.0
	if waits and battle.hero.magic < battle.hero.data.skills[place].magic_cost + 8:
		return battle.hero.data.basic_attack
	if enemy.marks >= 7 and not waits:
		return _first_usable(battle, [&"sentenca", &"arremesso_de_processo"])
	var wanted: Array[StringName] = []
	var can_heal: bool = enemy.data.phases.any(func(phase: EnemyPhaseData) -> bool: return phase.moves.any(_heals))
	if (can_heal or enemy.data.moves.any(_heals)) and not enemy.has_curse(&"indeferido"):
		wanted.append(&"recurso_negado")
	if enemy.life > 100.0 and not enemy.has_curse(&"agravado"):
		wanted.append(&"agravante")
	if enemy.life > 60.0 and enemy.marks <= 7 and not enemy.has_curse(&"juros_de_mora"):
		wanted.push_front(&"juros_de_mora")
		wanted.push_front(&"divida_ativa")
	if enemy.life > 40.0 and not enemy.has_curse(&"intimado"):
		wanted.append(&"intimacao")
	wanted.append(&"arremesso_de_processo")
	return _first_usable(battle, wanted)


func _heals(move: EnemyMoveData) -> bool:
	return move.heal_ratio > 0.0 or move.drain > 0.0


func _play_anderson(battle: Battle) -> SkillData:
	var hero: BattleHero = battle.hero
	var enemy: BattleEnemy = battle.enemies[_target(battle)]
	var has_drunk: Callable = func(status: StringName) -> bool:
		return hero.drinks.any(func(active: ActiveDrink) -> bool: return active.data.status == status)
	var wanted: Array[StringName] = []
	if hero.drinks.is_empty() and _is_tough(battle) and _usable(battle, &"coquetel_cmyk") != null:
		return _usable(battle, &"coquetel_cmyk")
	# Vira vida quando a cura cabe e o efeito já rendeu.
	var is_ending: bool = hero.drinks.any(func(active: ActiveDrink) -> bool: return active.turns_left <= 1)
	if hero.missing_life_ratio() > 0.16 * hero.drinks.size() and (is_ending or hero.missing_life_ratio() > 0.5) and _usable(battle, &"recarga_pirata") != null:
		return _usable(battle, &"recarga_pirata")
	# O efeito que já vai acabar vira tinta.
	var missing: int = hero.inks.size() * hero.data.lab.maximum - hero.inks.reduce(func(sum: int, dose: int) -> int: return sum + dose)
	if missing >= 3 and hero.drinks.any(func(active: ActiveDrink) -> bool: return active.turns_left <= 1 or missing >= 4):
		if _usable(battle, &"limpar_cabecote") != null:
			return _usable(battle, &"limpar_cabecote")
	if battle.enemies.filter(func(other: BattleEnemy) -> bool: return other.is_alive()).size() > 1:
		wanted.append_array([&"tinta_preta", &"impressao_em_lote"])
	if hero.drinks.size() < hero.data.lab.dose_limit and enemy.life > 100.0:
		if not has_drunk.call(&"formula_vermelha"):
			wanted.append(&"beber_vermelha")
		if hero.life < hero.max_life * 0.7 and not has_drunk.call(&"formula_verde"):
			wanted.append(&"beber_verde")
	if enemy.intent().is_heavy and not enemy.has_curse(&"manchado"):
		wanted.push_front(&"arremessar_azul")
	wanted.append(&"arremessar_vermelha")
	if not enemy.has_curse(&"envenenado"):
		wanted.append(&"arremessar_verde")
	wanted.append(&"arremessar_azul")
	wanted.append_array([&"rascunho_vermelho", &"rascunho_verde", &"rascunho_azul"])
	# Só troca com os cartuchos quase vazios.
	if hero.inks.reduce(func(sum: int, dose: int) -> int: return sum + dose) <= hero.data.lab.maximum:
		wanted.push_front(&"trocar_cartucho")
	return _first_usable(battle, wanted)


func _play_pedro(battle: Battle) -> SkillData:
	var hero: BattleHero = battle.hero
	var hand: CardHand = hero.hand
	if _usable(battle, &"carta_na_manga") != null:
		return _usable(battle, &"carta_na_manga")
	if _is_tough(battle) and _usable(battle, &"ate_a_falha") != null:
		return _usable(battle, &"ate_a_falha")
	var best: CardData = hand.at(_best_card(battle, hero.data.basic_attack))
	# A carga vale na carta que já fecha uma combinação.
	if hand.combo_with(best) != CardHand.Combo.NONE and not battle.enemies[_target(battle)].intent().is_heavy:
		if _usable(battle, &"carga_maxima") != null:
			return _usable(battle, &"carga_maxima")
	# A vermelha repetida três vezes passa de qualquer outra jogada.
	if hand.last_played != null and hand.last_played.skill.power >= best.skill.power and _usable(battle, &"drop_set") != null:
		return _usable(battle, &"drop_set")
	# Sem trinca à vista, junta a mão vermelha.
	var red_hand: SkillData = _usable(battle, &"viciar_vermelha")
	if red_hand != null and battle.enemies[_target(battle)].life > 60.0:
		var held: Array[CardData] = hand.cards + hand.sequence()
		if not hand.cards.any(func(card: CardData) -> bool: return held.count(card) >= hero.data.deck.combo_length):
			return red_hand
	# A mão que já fecha uma combinação sozinha rende três golpes em uma ação.
	if _usable(battle, &"chuva_de_cartas") != null:
		return _usable(battle, &"chuva_de_cartas")
	if _usable(battle, &"treino_completo") != null:
		return _usable(battle, &"treino_completo")
	if _usable(battle, &"superset") != null:
		return _usable(battle, &"superset")
	# Falta uma para a trinca e ela não está na mão: marca no baralho.
	for mark: SkillData in _ways_to_use(battle):
		if mark.next_card != null and hand.combo_with(mark.next_card) == CardHand.Combo.ALL_SAME:
			if mark.next_card not in hand.cards and _usable(battle, mark.id) != null:
				return mark
	var last: CardData = hand.last_played
	if last != null and hand.combo_with(last) == CardHand.Combo.ALL_SAME:
		if _usable(battle, &"mais_uma_repeticao") != null and _card_score(battle, last) >= _card_score(battle, best):
			return _usable(battle, &"mais_uma_repeticao")
	return hero.data.basic_attack


func _play_daniel(battle: Battle) -> SkillData:
	var hero: BattleHero = battle.hero
	if hero.gauge < 45 and _is_tough(battle) and hero.magic >= 18 and _usable(battle, &"conta_smurf") != null:
		return _usable(battle, &"conta_smurf")
	if hero.gauge >= 45 and _usable(battle, &"carry") != null:
		# A pancada grande sai com a força emprestada; de resto, o espírito rende mais em campo.
		if hero.drinks.is_empty() and not hero.summons.is_empty() and hero.summons[0].turns_left <= 2 and _usable(battle, &"incorporar") != null:
			return _usable(battle, &"incorporar")
		return _usable(battle, &"carry")
	if hero.gauge >= HIGH_TILT and not hero.keeps_turn():
		return _first_usable(battle, [&"respira_fundo", &"invocar", &"espirito_bugado"])
	if hero.summons.is_empty() and _usable(battle, &"raid") != null:
		return _usable(battle, &"raid")
	if not hero.summons.is_empty() and hero.summons[0].turns_left <= 1 and _usable(battle, &"speedrun") != null:
		return _usable(battle, &"speedrun")
	if hero.summons.size() > 1 and _usable(battle, &"duo") != null:
		return _usable(battle, &"duo")
	var has_healer: bool = hero.summons.any(func(summon: ActiveSummon) -> bool: return summon.data.heal_ratio > 0.0)
	if hero.missing_life_ratio() > 0.3 and not has_healer and _usable(battle, &"suporte") != null:
		return _usable(battle, &"suporte")
	# Um bugado basta: o mesmo inimigo não perde a vez duas vezes seguidas.
	var wanted: Array[StringName] = [&"invocar"]
	if not hero.summons.any(func(summon: ActiveSummon) -> bool: return summon.data.intent_effect != SkillData.IntentEffect.NONE):
		wanted.push_front(&"espirito_bugado")
	if hero.summons.size() < 2:
		wanted.append(&"respira_fundo")
	return _first_usable(battle, wanted)
