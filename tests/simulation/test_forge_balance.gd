extends GutTest
## Quanto a forja ajuda contra o Rei Demônio, sozinha e com tudo da loja. As metas estão em docs/FORJA.md.

## Por ramo da árvore: a conta é a média dos três.
const FIGHTS: int = 200
const BRANCHES: int = 3
const ShopBalance := preload("res://tests/simulation/test_shop_balance.gd")
const LEVEL: int = 20
## Sem forja, e cada caminho no último nível, sem e com têmpera.
const NOTHING: int = 0
const TEMPERED_FROM: int = 4
const CASES: Array[String] = ["nada", "fúria", "guarda", "ofício", "fúria+", "guarda+", "ofício+"]
## Quanto a forja sozinha pode somar, em pontos, sem e com têmpera.
const MOST_GAIN: float = 12.0
const MOST_TEMPERED_GAIN: float = 20.0
## Forja com tudo da loja.
const HIGHEST_KING: float = 95.0
## Margem do sorteio.
const TOLERANCE: float = 5.0

var _config: CampaignConfig = load("res://data/campaign_config.tres")


# Em três partes, para dar para rodar ao mesmo tempo.
func test_forge_helps_the_first_three() -> void:
	_check(_config.heroes_to_finish.slice(0, 3))


func test_forge_helps_the_middle_three() -> void:
	_check(_config.heroes_to_finish.slice(3, 6))


func test_forge_helps_the_last_three() -> void:
	_check(_config.heroes_to_finish.slice(6))


func _check(heroes: Array[StringName]) -> void:
	var simulator := BattleSimulator.new()
	var mode: ModeData = load("res://data/modes/aventura.tres")
	var fighters: Array[HeroData] = []
	var kings: Array[EnemyData] = []
	var shop: Node = autofree(ShopBalance.new())
	for id: StringName in heroes:
		kings.append(load("res://data/enemies/rei_%s.tres" % id))
		for bought: String in ["nada", "tudo"]:
			var plain: Array[HeroData] = []
			for branch: int in BRANCHES:
				plain.append(shop._hero(id, bought, LEVEL, branch))
			for case: int in CASES.size():
				for branch: int in BRANCHES:
					fighters.append(_forged(plain[branch], case))
	var all: Array[float] = []
	all.resize(fighters.size())
	var per_hero: int = CASES.size() * 2
	var simulate: Callable = func(place: int) -> void:
		var i: int = place / BRANCHES
		var extras: Dictionary[ItemData, int] = {}
		if i % per_hero >= CASES.size():
			for item: StringName in ShopBalance.BAG:
				extras[_config.item_by_id(item)] = 1
		var foes: Array[EnemyData] = [kings[i / per_hero]]
		all[place] = simulator.run(fighters[place], mode, foes, 3, FIGHTS, 500 + place % BRANCHES, extras).x
	WorkerThreadPool.wait_for_group_task_completion(WorkerThreadPool.add_group_task(simulate, all.size()))
	var results: Array[float] = []
	for i: int in all.size() / BRANCHES:
		results.append((all[i * BRANCHES] + all[i * BRANCHES + 1] + all[i * BRANCHES + 2]) / BRANCHES)
	for h: int in heroes.size():
		var text: String = "%-9s" % heroes[h]
		var first: int = h * per_hero
		for case: int in CASES.size():
			text += "  %s %2.0f/%2.0f" % [CASES[case], results[first + case], results[first + CASES.size() + case]]
			var most: float = MOST_TEMPERED_GAIN if case >= TEMPERED_FROM else MOST_GAIN
			assert_lte(results[first + case], results[first] + most + TOLERANCE, "%s, só %s" % [heroes[h], CASES[case]])
			assert_lte(results[first + CASES.size() + case], HIGHEST_KING + TOLERANCE, "%s, loja e %s" % [heroes[h], CASES[case]])
		gut.p(text)


func _forged(plain: HeroData, case: int) -> HeroData:
	var hero: HeroData = plain.duplicate()
	hero.battle = plain.battle.duplicate()
	if case != NOTHING:
		var path: WeaponPathData = hero.battle.weapon_paths[(case - 1) % hero.battle.weapon_paths.size()]
		hero.battle.weapon = path.at(path.levels.size(), case >= TEMPERED_FROM)
		hero.battle.magic += hero.battle.weapon.magic_change
	return hero
