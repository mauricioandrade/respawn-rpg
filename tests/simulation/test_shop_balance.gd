extends GutTest
## Quanto a loja ajuda contra os generais e o Rei: cada compra sozinha e tudo junto.

## Por ramo da árvore: a conta é a média dos três.
const FIGHTS: int = 80
const BRANCHES: int = 3
const RegionFive := preload("res://tests/simulation/test_region_five_path.gd")
const CASES: Array[String] = ["nada", "bolsa", "marmita", "vela", "receita", "costura", "tudo"]
const BAG: Array[StringName] = [&"cha_de_boldo", &"rojao"]
## Comprar tudo ajuda muito, mas não pode ganhar sozinho.
const HIGHEST_KING: float = 95.0

var _config: CampaignConfig = load("res://data/campaign_config.tres")


func test_shop_helps_without_deciding_the_king() -> void:
	var simulator := BattleSimulator.new()
	var mode: ModeData = load("res://data/modes/aventura.tres")
	var heroes: Array[StringName] = _config.heroes_to_finish
	var total: int = heroes.size() * CASES.size()
	var fighters: Array[HeroData] = []
	for i: int in total * 2:
		var id: StringName = heroes[i / 2 / CASES.size()]
		for branch: int in BRANCHES:
			fighters.append(_hero(id, CASES[i / 2 % CASES.size()], 18 if i % 2 == 0 else 20, branch))
	var results: Array[float] = []
	results.resize(fighters.size())
	var simulate: Callable = func(place: int) -> void:
		var i: int = place / BRANCHES
		var id: StringName = heroes[i / 2 / CASES.size()]
		var name: String = CASES[i / 2 % CASES.size()]
		var enemy: String = RegionFive.GENERALS[id] if i % 2 == 0 else "rei_%s" % id
		var extras: Dictionary[ItemData, int] = {}
		if name in ["bolsa", "tudo"]:
			for item: StringName in BAG.slice(0, 2 if name == "tudo" else 1):
				extras[_config.item_by_id(item)] = 1
		results[place] = simulator.run(fighters[place], mode, [load("res://data/enemies/%s.tres" % enemy)] as Array[EnemyData], 3, FIGHTS, 40 + i / 2 / CASES.size() + 100 * (place % BRANCHES), extras).x
	WorkerThreadPool.wait_for_group_task_completion(WorkerThreadPool.add_group_task(simulate, results.size()))
	var means: Array[float] = []
	for i: int in total * 2:
		means.append((results[i * BRANCHES] + results[i * BRANCHES + 1] + results[i * BRANCHES + 2]) / BRANCHES)
	for h: int in heroes.size():
		var text: String = "%-9s" % heroes[h]
		for c: int in CASES.size():
			var at: int = (h * CASES.size() + c) * 2
			text += "  %s %2.0f/%2.0f" % [CASES[c], means[at], means[at + 1]]
		gut.p(text)
		var first: int = h * CASES.size() * 2
		var last: int = first + (CASES.size() - 1) * 2
		assert_gt(means[last + 1], means[first + 1], heroes[h])
		assert_lt(means[last + 1], HIGHEST_KING, heroes[h])


func _hero(id: StringName, bought: String, level: int, branch: int) -> HeroData:
	var hero: HeroData = (load("res://data/heroes/%s.tres" % id) as HeroData).duplicate()
	var progress := HeroProgress.new(hero.battle, _config)
	progress.level = level
	progress.coins = 9999
	for keepsake: KeepsakeData in _config.keepsakes:
		if keepsake.owner == id:
			progress.carry(keepsake)
	if bought in ["costura", "tudo"]:
		progress.stitch()
		progress.stitch()
	if bought in ["marmita", "tudo"]:
		progress.eat(_config.meal_by_id(&"caldo_de_mocoto"))
	if bought in ["vela", "tudo"]:
		progress.acquire(load("res://data/gear/vela_reserva.tres"))
	if bought in ["receita", "tudo"]:
		progress.acquire(load("res://data/gear/receita_do_avo.tres"))
	var equipped: Array[SkillData] = BattleSimulator.equip_with_tree(progress, hero, RegionFive.LAST_BUILDS[id], branch)
	hero.battle = progress.stats.duplicate()
	hero.battle.skills = equipped
	return hero
