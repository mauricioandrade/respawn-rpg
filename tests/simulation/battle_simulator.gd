class_name BattleSimulator
extends RefCounted
## Versão em GDScript de tools/simular_combate.py, usando as regras de verdade de core/.
## O jogador simulado é razoável, mas faz uma ação aleatória em uma de cada quatro.

const MISTAKE_CHANCE: float = 0.25
const MAX_TURNS: int = 40
const LOW_LIFE: float = 0.42
const HIGH_TILT: int = 75

var _config: CombatConfig = load("res://data/combat_config.tres")
var _potion: ItemData = load("res://data/items/pocao.tres")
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


func _fight(battle: Battle, strategy: Callable, rng: RandomNumberGenerator) -> void:
	battle.start()
	while battle.outcome == Battle.Outcome.ONGOING and battle.turn <= MAX_TURNS:
		var action: BattleAction
		if rng.randf() < MISTAKE_CHANCE:
			var options: Array[BattleAction] = battle.valid_actions()
			action = options[rng.randi_range(0, options.size() - 1)]
		elif battle.hero.life < battle.hero.max_life * LOW_LIFE and battle.items[_potion] > 0:
			action = BattleAction.use_item(_potion)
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


func _play_dodo(battle: Battle) -> SkillData:
	var fail: SkillData = battle.hero.data.skills[0]
	return fail if battle.hero.can_pay(fail) else battle.hero.data.basic_attack


func _play_binga(battle: Battle) -> SkillData:
	var skills: Array[SkillData] = battle.hero.data.skills
	if not battle.hero.can_pay(skills[1]):
		return skills[2]
	return skills[1] if skills[1].consumed_status in battle.enemies[_target(battle)].statuses else skills[0]


func _play_daniel(battle: Battle) -> SkillData:
	var hero: BattleHero = battle.hero
	var skills: Array[SkillData] = hero.data.skills
	var wants_spirit: bool = hero.has_room_for(skills[0].summon)
	if hero.gauge >= HIGH_TILT or (wants_spirit and not hero.can_pay(skills[0])):
		return skills[1]
	return skills[0] if wants_spirit else hero.data.basic_attack
