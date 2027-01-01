class_name QueueSimulator
extends RefCounted
## Joga a Fila dos Vencidos com as regras de verdade, para medir quem chega ao fim.

const PATH: GDScript = preload("res://tests/simulation/test_region_five_path.gd")
const LAST_LEVEL: int = 20
const QUEUE: QueueData = preload("res://data/challenges/fila.tres")


## Como quem acabou de vencer o Rei. forge_level: nível da arma no primeiro caminho, com a lembrança do próprio herói.
static func arrival(hero: HeroData, forge_level: int = 0) -> ProgressSnapshot:
	var start := ProgressSnapshot.new()
	start.level = LAST_LEVEL
	start.life = 9999.0
	start.magic = 9999
	# Alguns generais se curam com o que levam do bolso.
	start.coins = 200
	start.items = {&"pocao": 3}
	for skill: SkillData in hero.battle.later_skills:
		start.skills.append(skill.id)
	for fusion: FusionData in hero.battle.fusions:
		start.skills.append(fusion.result.id)
	start.equipped.assign(PATH.LAST_BUILDS[hero.id])
	if forge_level > 0:
		start.weapon_path = hero.battle.weapon_paths[0].id
		start.weapon_level = forge_level
		for keepsake: KeepsakeData in (load("res://data/campaign_config.tres") as CampaignConfig).keepsakes:
			if keepsake.owner == hero.id:
				start.keepsake = keepsake.id
	return start


## Devolve quantos por cento passaram de cada chefe e, no fim, a média de turnos de quem terminou.
static func run(hero: HeroData, mode: ModeData, tries: int, random_seed: int, forge_level: int = 0, queue: QueueData = QUEUE) -> Array[float]:
	var config: CampaignConfig = load("res://data/campaign_config.tres")
	var combat: CombatConfig = load("res://data/combat_config.tres")
	var simulator := BattleSimulator.new()
	var rng := RandomNumberGenerator.new()
	rng.seed = random_seed
	var passed: Array[float] = []
	passed.resize(queue.stages.size())
	passed.fill(0.0)
	var turns: float = 0.0
	for i: int in tries:
		var campaign := HeroProgress.new(hero.battle, config)
		campaign.restore(arrival(hero, forge_level))
		BattleSimulator.grow_tree(campaign, i)
		var attempt := QueueRun.new(queue, hero, campaign.snapshot(), config)
		while not attempt.is_lost and not attempt.is_finished():
			var battle := Battle.new(
				attempt.progress.stats, attempt.progress.items, [attempt.next_enemy()] as Array[EnemyData], mode, combat, rng
			)
			battle.hero.enter_with(attempt.progress.life, attempt.progress.magic)
			battle.purse = attempt.progress.coins
			simulator._fight(battle, simulator._strategies[hero.id], rng)
			attempt.record(battle)
			if not attempt.is_lost:
				passed[attempt.wins - 1] += 100.0 / tries
		if attempt.is_finished():
			turns += attempt.turns
	passed.append(turns / maxf(1.0, passed[-1] * tries / 100.0))
	return passed
