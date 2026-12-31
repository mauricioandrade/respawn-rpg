extends GutTest
## A árvore: pontos do nível, ordem dos nós, o que cada um muda e o save.
## Os ramos daqui são de teste; os de verdade ficam em data/tree/.

var _config: CampaignConfig = load("res://data/campaign_config.tres")
var _attack: SkillData = _skill("atacar")
var _jet: SkillData = _skill("jato")
var _refill: SkillData = _skill("reabastecer")
var _barrier: SkillData = _skill("barreira_de_calor")
var _base: HeroBattleData
var _water: TreeBranchData
var _fire: TreeBranchData
var _station: TreeBranchData


func before_each() -> void:
	_water = _branch(&"agua", [
		_node([_change(_jet, "power", 1.5)]),
		_node([_change(_jet, "power", 1.0, 2.0)]),
		_node([_change(_barrier, "barrier:damage_multiplier", 1.0, -0.05)], _barrier),
		_node([]),
	])
	_fire = _branch(&"fogo", [
		_node([_change(_jet, "magic_cost", 1.0, 3.0), _change(_attack, "power", 2.0)]),
		_node([]),
		_node([]),
		_node([], _skill("bituca_acesa")),
	])
	_station = _branch(&"posto", [_node([_change(_refill, "magic_restored", 1.0, 4.0)]), _node([], null, 4), _node([]), _node([])])
	_base = ((load("res://data/heroes/binga.tres") as HeroData).battle).duplicate()
	_base.tree_branches = [_water, _fire, _station] as Array[TreeBranchData]


func _skill(id: String) -> SkillData:
	return load("res://data/skills/%s.tres" % id)


func _change(skill: SkillData, property: String, multiplier: float, add: float = 0.0) -> SkillChange:
	var change := SkillChange.new()
	change.skill = skill
	change.property = property
	change.multiplier = multiplier
	change.add = add
	return change


func _node(changes: Array[SkillChange], needed: SkillData = null, magic: int = 0) -> TreeNodeData:
	var node := TreeNodeData.new()
	node.changes = changes
	node.needed_skill = needed
	node.magic_change = magic
	return node


func _branch(id: StringName, nodes: Array[TreeNodeData]) -> TreeBranchData:
	var branch := TreeBranchData.new()
	branch.id = id
	branch.nodes = nodes
	return branch


func _at_level(level: int, change: Callable = func(_saved: Dictionary) -> void: pass) -> HeroProgress:
	return _reload(HeroProgress.new(_base, _config), func(saved: Dictionary) -> void:
		saved["level"] = float(level)
		change.call(saved)
	)


func _reload(from: HeroProgress, change: Callable = func(_saved: Dictionary) -> void: pass) -> HeroProgress:
	var saved: Dictionary = JSON.parse_string(JSON.stringify(from.snapshot().to_dictionary()))
	change.call(saved)
	var other := HeroProgress.new(_base, _config)
	other.restore(ProgressSnapshot.from_dictionary(saved))
	return other


func _light(progress: HeroProgress, branch: TreeBranchData, times: int) -> void:
	for i: int in times:
		progress.tree.light(branch)


func test_one_point_every_even_level_and_ten_in_all() -> void:
	for pair: Array in [[1, 0], [2, 1], [3, 1], [4, 2], [14, 7], [20, 10]]:
		assert_eq(_at_level(pair[0]).tree.points(), pair[1], "nível %d" % pair[0])
	assert_eq(_config.tree.points_at(_config.max_level()), 10)


func test_leveling_up_in_a_fight_gives_the_point() -> void:
	var progress := HeroProgress.new(_base, _config)
	progress._gain_experience(_config.experience_needed[0])
	assert_eq(progress.level, 2)
	assert_eq(progress.tree.points(), 1)


func test_nodes_light_in_order_and_cost_points() -> void:
	var progress: HeroProgress = _at_level(20)
	var left: Array[int] = [9, 8, 6, 3]
	for i: int in 4:
		assert_same(progress.tree.next_node(_station), _station.nodes[i])
		progress.tree.light(_station)
		assert_eq(progress.tree.points(), left[i])
	assert_null(progress.tree.next_node(_station))
	progress.tree.light(_station)
	assert_eq(progress.tree.lit_in(_station), 4, "o ramo já acabou")


func test_points_close_only_one_branch() -> void:
	var progress: HeroProgress = _at_level(20)
	_light(progress, _station, 4)
	_light(progress, _fire, 4)
	assert_eq(progress.tree.lit_in(_fire), 2)
	_light(progress, _water, 4)
	assert_eq(progress.tree.lit_in(_water), 1)
	assert_eq(progress.tree.points(), 0)


func test_without_points_nothing_lights() -> void:
	var progress: HeroProgress = _at_level(1)
	assert_false(progress.tree.can_light(_water))
	progress.tree.light(_water)
	assert_eq(progress.tree.lit_in(_water), 0)


func test_node_waits_for_its_skill() -> void:
	var progress: HeroProgress = _at_level(20)
	_light(progress, _water, 3)
	assert_eq(progress.tree.lit_in(_water), 2)
	assert_false(progress.tree.is_revealed(_water.nodes[2]))
	assert_false(progress.tree.is_revealed(_fire.nodes[3]), "a Maestria também se esconde")
	progress.learn(_barrier)
	assert_true(progress.tree.is_revealed(_water.nodes[2]))
	progress.tree.light(_water)
	assert_eq(progress.tree.lit_in(_water), 3)


func test_branches_add_up_on_the_same_skill() -> void:
	var progress: HeroProgress = _at_level(20)
	_light(progress, _water, 2)
	_light(progress, _fire, 1)
	var jet: SkillData = progress.stats.skills[0]
	assert_eq(jet.id, &"jato")
	assert_almost_eq(jet.power, _jet.power * 1.5 + 2.0, 0.001)
	assert_eq(jet.magic_cost, _jet.magic_cost + 3)
	assert_almost_eq(progress.stats.basic_attack.power, _attack.power * 2.0, 0.001)
	assert_same(progress.stats.skills[1], _base.skills[1], "a que nenhum nó muda é a mesma")


func test_the_skill_on_file_never_changes() -> void:
	var listed: Array[SkillData] = _base.skills.duplicate()
	var before: Array = [_jet.power, _jet.magic_cost, _barrier.barrier.damage_multiplier]
	var progress: HeroProgress = _at_level(20)
	progress.learn(_barrier)
	_light(progress, _water, 3)
	_light(progress, _fire, 1)
	var worn: SkillData = progress.stats.skills.back()
	assert_eq(worn.id, _barrier.id)
	assert_almost_eq(worn.barrier.damage_multiplier, before[2] - 0.05, 0.001)
	assert_eq(worn.barrier.turns, _barrier.barrier.turns)
	assert_eq([_jet.power, _jet.magic_cost, _barrier.barrier.damage_multiplier], before)
	assert_eq(_base.skills, listed, "a lista da ficha também não")


func test_a_variant_improves_inside_its_skill() -> void:
	var thrown: SkillData = _skill("arremessar_vermelha")
	_station.nodes[0].changes = [_change(thrown, "power", 2.0)] as Array[SkillChange]
	var progress: HeroProgress = _at_level(2)
	progress.tree.light(_station)
	var formula: SkillData = progress.tree.improved(_skill("formula_vermelha"))
	assert_almost_eq(formula.variants[1].power, thrown.power * 2.0, 0.001)
	assert_same(formula.variants[0], _skill("formula_vermelha").variants[0])


func test_description_changes_with_the_number() -> void:
	_station.nodes[0].changes[0].description = "Recupera 28."
	var progress: HeroProgress = _at_level(2)
	progress.tree.light(_station)
	assert_eq(progress.tree.improved(_refill).description, "Recupera 28.")
	assert_eq(progress.tree.improved(_refill).magic_restored, _refill.magic_restored + 4)


func test_improved_skills_still_work_in_a_fusion_and_in_the_build() -> void:
	var progress: HeroProgress = _at_level(20)
	_light(progress, _water, 1)
	progress.toggle(_jet)
	assert_false(progress.is_equipped(_jet))
	progress.toggle(_jet)
	assert_true(progress.is_equipped(_jet))
	progress.learn(_barrier)
	assert_true(progress.can_fuse(_base.fusions[1]))


func test_an_improved_skill_hits_harder_in_battle() -> void:
	var damages: Array[float] = []
	for nodes: int in [0, 1]:
		var progress: HeroProgress = _at_level(2)
		_light(progress, _water, nodes)
		var battle := _battle(progress)
		var life: float = battle.enemies[0].life
		var jet: SkillData = battle.hero.data.skills[0]
		assert_true(battle.is_valid(BattleAction.use_skill(jet, 0)))
		battle.act(BattleAction.use_skill(jet, 0))
		damages.append(life - battle.enemies[0].life)
	assert_gt(damages[1], damages[0])


func test_reset_is_free_and_takes_the_extra_magic_back() -> void:
	var progress: HeroProgress = _at_level(20)
	var magic: int = progress.stats.magic
	_light(progress, _station, 2)
	assert_eq(progress.stats.magic, magic + 4)
	progress.recover(1.0)
	progress.tree.reset()
	assert_eq(progress.stats.magic, magic)
	assert_eq(progress.magic, magic)
	assert_eq(progress.tree.points(), 10)
	assert_same(progress.stats.skills[2], _refill)


func test_save_keeps_the_tree() -> void:
	var progress: HeroProgress = _at_level(20)
	progress.learn(_barrier)
	_light(progress, _water, 3)
	_light(progress, _station, 2)
	progress.recover(1.0)
	var other: HeroProgress = _reload(progress)
	assert_eq(other.tree.lit_in(_water), 3)
	assert_eq(other.tree.lit_in(_station), 2)
	assert_eq(other.tree.points(), progress.tree.points())
	assert_eq(other.stats.magic, progress.stats.magic)
	assert_eq(other.magic, progress.magic)
	assert_almost_eq(other.stats.skills[0].power, progress.stats.skills[0].power, 0.001)


func test_old_save_opens_with_an_empty_tree_and_the_points() -> void:
	var progress: HeroProgress = _at_level(13, func(saved: Dictionary) -> void: assert_true(saved.erase("tree")))
	assert_eq(progress.tree.points(), 6)
	assert_same(progress.stats.skills[0], _jet)


func test_save_beyond_the_rules_lights_only_what_fits() -> void:
	var progress: HeroProgress = _at_level(4, func(saved: Dictionary) -> void: saved["tree"] = {"agua": 99.0, "sumiu": 2.0})
	assert_eq(progress.tree.lit_in(_water), 2)
	assert_eq(progress.tree.points(), 0)
	assert_false(progress.snapshot().tree.has(&"sumiu"))


func test_broken_tree_is_refused() -> void:
	var saved: Dictionary = JSON.parse_string(JSON.stringify(_at_level(4).snapshot().to_dictionary()))
	for wrong: Variant in [3.0, [], {"agua": -1.0}, {"agua": "2"}]:
		assert_null(ProgressSnapshot.from_dictionary(saved.merged({"tree": wrong}, true)), str(wrong))


func _battle(progress: HeroProgress) -> Battle:
	var config: CombatConfig = (load("res://data/combat_config.tres") as CombatConfig).duplicate()
	config.min_variation = 1.0
	config.max_variation = 1.0
	var enemies: Array[EnemyData] = [load("res://data/enemies/gosma_de_musgo.tres")]
	var battle := Battle.new(progress.stats, {}, enemies, load("res://data/modes/aventura.tres"), config, RandomNumberGenerator.new())
	battle.start()
	return battle
