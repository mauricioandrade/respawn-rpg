class_name BattleSimulator
extends RefCounted
## Versão em GDScript de tools/simular_combate.py, usando as regras de verdade de core/.
## O jogador simulado é razoável, mas faz uma ação aleatória em uma de cada quatro.

const MISTAKE_CHANCE: float = 0.25
const MAX_TURNS: int = 40
const LOW_LIFE: float = 0.42
const HIGH_TILT: int = 75
const SOAKED: StringName = &"encharcado"

var _config: CombatConfig = load("res://data/combat_config.tres")
var _potion: ItemData = load("res://data/items/pocao.tres")
var _campaign: CampaignConfig = load("res://data/campaign_config.tres")
var _strategies: Dictionary[StringName, Callable] = {
	&"dodo": _play_dodo,
	&"binga": _play_binga,
	&"daniel": _play_daniel,
}


## Devolve x = vitórias em porcentagem, y = média de turnos das vitórias
## e z = porcentagem média da vida perdida nas vitórias.
func run(
	hero: HeroData, mode: ModeData, enemies: Array[EnemyData], potions: int, fights: int, random_seed: int
) -> Vector3:
	var rng := RandomNumberGenerator.new()
	rng.seed = random_seed
	var wins: int = 0
	var turns: int = 0
	var lost: float = 0.0
	for i: int in fights:
		var battle := Battle.new(hero.battle, {_potion: potions}, enemies, mode, _config, rng)
		_fight(battle, _strategies[hero.id], rng)
		if battle.outcome == Battle.Outcome.VICTORY:
			wins += 1
			turns += battle.turn
			lost += battle.hero.missing_life_ratio()
	return Vector3(100.0 * wins / fights, float(turns) / maxi(1, wins), 100.0 * lost / maxi(1, wins))


## Joga as batalhas em ordem, com vida, magia, poções e nível passando de uma para a outra.
## Devolve um Vector4 por batalha: x = quantos por cento chegaram e venceram, y = turnos,
## z = porcentagem da vida perdida e w = nível médio ao entrar.
func run_path(
	hero: HeroData, mode: ModeData, path: Array[Array], fights: int, random_seed: int
) -> Array[Vector4]:
	var rng := RandomNumberGenerator.new()
	rng.seed = random_seed
	var totals: Array[Vector4] = []
	totals.resize(path.size())
	for i: int in fights:
		var progress := HeroProgress.new(hero.battle, _campaign)
		for step: int in path.size():
			var enemies: Array[EnemyData] = []
			enemies.assign(path[step])
			# O acampamento fica depois da quarta luta, e dá para voltar a ele antes do chefe.
			# O jogador compra poções até ter três, se as moedas derem.
			if step == path.size() - 3 or step == path.size() - 1:
				progress.recover(mode.camp_heal_ratio)
				while progress.items[_potion] < 3 and progress.can_buy(_potion):
					progress.buy(_potion)
			var level: int = progress.level
			var before: float = progress.life
			var battle := Battle.new(progress.stats, progress.items, enemies, mode, _config, rng)
			battle.hero.enter_with(progress.life, progress.magic)
			_fight(battle, _strategies[hero.id], rng)
			if battle.outcome != Battle.Outcome.VICTORY:
				break
			var lost: float = 100.0 * (before - battle.hero.life) / battle.hero.max_life
			totals[step] += Vector4(1.0, battle.turn, lost, level)
			progress.win(battle)
	for step: int in path.size():
		var wins: float = maxf(1.0, totals[step].x)
		totals[step] = Vector4(100.0 * totals[step].x / fights, totals[step].y / wins, totals[step].z / wins, totals[step].w / wins)
	return totals


func _fight(battle: Battle, strategy: Callable, rng: RandomNumberGenerator) -> void:
	battle.start()
	while battle.outcome == Battle.Outcome.ONGOING and battle.turn <= MAX_TURNS:
		var action: BattleAction
		if rng.randf() < MISTAKE_CHANCE:
			var options: Array[BattleAction] = battle.valid_actions()
			action = options[rng.randi_range(0, options.size() - 1)]
		elif battle.hero.life < battle.hero.max_life * LOW_LIFE and battle.items[_potion] > 0:
			action = BattleAction.use_item(_potion)
		elif _expects_heavy_hit(battle) and _blocker(battle) != null:
			action = BattleAction.use_skill(_blocker(battle), _target(battle))
		elif _expects_heavy_hit(battle) and not battle.hero.is_defending:
			action = BattleAction.defend()
		else:
			action = BattleAction.use_skill(strategy.call(battle), _target(battle))
		battle.act(action)


func _expects_heavy_hit(battle: Battle) -> bool:
	return battle.enemies.any(
		func(enemy: BattleEnemy) -> bool: return enemy.is_alive() and enemy.intent().is_heavy
	)


# O primeiro ainda de pé.
func _target(battle: Battle) -> int:
	return battle.enemies.find_custom(func(enemy: BattleEnemy) -> bool: return enemy.is_alive())


## A habilidade, se ele está levando e dá para usar agora no alvo.
func _usable(battle: Battle, id: StringName) -> SkillData:
	for skill: SkillData in battle.hero.data.skills:
		if skill.id == id and battle.is_valid(BattleAction.use_skill(skill, _target(battle))):
			return skill
	return null


## Algo que impeça o golpe forte já anunciado, em vez de só defender.
func _blocker(battle: Battle) -> SkillData:
	if not battle.enemies[_target(battle)].intent().is_heavy:
		return null
	for skill: SkillData in battle.hero.data.skills:
		if skill.intent_effect != SkillData.IntentEffect.NONE and _usable(battle, skill.id) != null:
			return skill
	return null


# A primeira da lista que der para usar; sem nenhuma, o ataque simples.
func _first_usable(battle: Battle, ids: Array[StringName]) -> SkillData:
	for id: StringName in ids:
		var skill: SkillData = _usable(battle, id)
		if skill != null:
			return skill
	return battle.hero.data.basic_attack


func _play_dodo(battle: Battle) -> SkillData:
	return _first_usable(battle, [&"reprovado", &"expulso_de_sala"])


func _play_binga(battle: Battle) -> SkillData:
	var alive: Array[BattleEnemy] = battle.enemies.filter(func(enemy: BattleEnemy) -> bool: return enemy.is_alive())
	var is_group: bool = alive.size() > 1
	var is_soaked: bool = SOAKED in battle.enemies[_target(battle)].statuses
	var bolts: Array[StringName] = [&"faisca", &"curto_circuito"]
	var water: Array[StringName] = [&"jato", &"poca"]
	if is_group:
		bolts.reverse()
		water.reverse()
	var skill: SkillData = _first_usable(battle, bolts)
	if skill == battle.hero.data.basic_attack:
		return _first_usable(battle, [&"reabastecer"])
	return skill if is_soaked else _first_usable(battle, water)


func _play_daniel(battle: Battle) -> SkillData:
	var hero: BattleHero = battle.hero
	if hero.gauge >= HIGH_TILT:
		return _first_usable(battle, [&"respira_fundo", &"invocar", &"espirito_bugado"])
	# Um bugado basta: o mesmo inimigo não perde a vez duas vezes seguidas.
	var wanted: Array[StringName] = [&"invocar"]
	if not hero.summons.any(func(summon: ActiveSummon) -> bool: return summon.data.intent_effect != SkillData.IntentEffect.NONE):
		wanted.push_front(&"espirito_bugado")
	if hero.summons.size() < 2:
		wanted.append(&"respira_fundo")
	return _first_usable(battle, wanted)
