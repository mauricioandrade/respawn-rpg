extends GutTest
## Cada uma das 72 lutas trocadas é justa para quem acabou de vencer o Rei, no modo Aventura, sem forja nem lembrança.

const FIGHTS: int = 200
const LOWEST_WINS: float = 40.0
const HIGHEST_WINS: float = 80.0
const LONGEST: float = 25.0
const LAST_LEVEL: int = 20
const PATH: GDScript = preload("res://tests/simulation/test_region_five_path.gd")
const LIST: SwappedRecordList = preload("res://data/challenges/fichas.tres")


func test_every_swapped_fight_is_fair() -> void:
	var simulator := BattleSimulator.new()
	simulator.uses_tree = true
	var mode: ModeData = load("res://data/modes/aventura.tres")
	var fights: Array[Array] = []
	for id: StringName in WorldRooms.HEROES:
		var hero: HeroData = load("res://data/heroes/%s.tres" % id)
		for record: SwappedRecordData in LIST.open_to(id):
			fights.append([hero, _arrival(hero), record.enemy_for(id)])
	var results: Array[Vector4] = []
	results.resize(fights.size())
	var simulate := func(i: int) -> void:
		results[i] = simulator.run_path(
			fights[i][0], mode, [[fights[i][2]]] as Array[Array], FIGHTS, 400 + i, fights[i][1],
			[] as Array[SkillData], -1, [] as Array[StringName], [] as Array[int]
		)[0]
	WorkerThreadPool.wait_for_group_task_completion(WorkerThreadPool.add_group_task(simulate, fights.size()))
	for i: int in fights.size():
		var label: String = "%s / %s: %d%% em %d turnos" % [fights[i][0].id, fights[i][2].id, results[i].x, results[i].y]
		assert_between(results[i].x, LOWEST_WINS, HIGHEST_WINS, label)
		assert_lte(results[i].y, LONGEST, label)


func _arrival(hero: HeroData) -> ProgressSnapshot:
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
	return start
