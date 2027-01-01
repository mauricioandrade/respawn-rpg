extends GutTest
## O que é próprio da região 1: rotas exclusivas, baú, acampamento e loja.

const FAST: float = 20.0
## Em segundos do jogo acelerado: um engasgo ao montar a sala gasta vários.
const TALK_TIMEOUT: float = 30.0
## Herói, sala, ponto, verbo, saída e o que fica marcado no progresso.
const ROUTES: Array[Array] = [
	["binga", "room_1d", "Thorns", "Queimar", "Route", &"1d_espinheiro"],
	["dodo", "room_1d", "Boulder", "Empurrar", "RouteDodo", &"1d_bloco"],
	["daniel", "room_1d", "Bars", "Mandar o espírito", "RouteDaniel", &"1d_grade"],
	["gustavo", "room_1c", "Bridge", "Atirar", "RouteGustavo", &"1c_ponte"],
	["serginho", "room_1d", "Crates", "Arrumar", "RouteSerginho", &"1d_caixas"],
	["rael", "room_1c", "Log", "Serrar", "RouteRael", &"1c_tronco"],
	["mauricio", "room_1c", "Seal", "Ler o mandado", "RouteMauricio", &"1c_portao"],
	["anderson", "room_1g", "Gear", "Pingar solvente", "RouteAnderson", &"1g_engrenagem"],
	["pedro", "room_1g", "Grate", "Levantar", "RoutePedro", &"1g_grade"],
]
const LESSONS: Array[Array] = [
	["binga", "Cistern"],
	["dodo", "Board"],
	["daniel", "Ghost"],
	["gustavo", "Target"],
	["serginho", "Pile"],
	["rael", "Blade"],
	["mauricio", "Bench"],
	["anderson", "Cauldron"],
	["pedro", "Table"],
]
const MOVING_PARTS: Array[Array] = [
	["dodo", "room_1d", "Boulder", "GateBoulder/Boulder"],
	["dodo", "room_1d", "Boulder", "GateBoulder/Rubble"],
	["daniel", "room_1d", "Bars", "GateBars/Lever"],
	["gustavo", "room_1c", "Bridge", "GateBridge/Plank"],
	["serginho", "room_1d", "Crates", "GateCrates/Crates/Crate1"],
	["serginho", "room_1d", "Crates", "GateCrates/Crates/Crate6"],
	["rael", "room_1c", "Log", "GateLog/Trunk/Middle"],
	["mauricio", "room_1c", "Seal", "GateSeal/DoorLeft"],
	["anderson", "room_1g", "Gear", "GateGear/Door"],
	["anderson", "room_1g", "Gear", "GateGear/Gear"],
	["pedro", "room_1g", "Grate", "GateGrate/Grate"],
]
const SAVES: String = "user://test_region_saves"


func before_each() -> void:
	# Nada aqui grava no save de verdade.
	GameState.saves = SaveRepository.new(SAVES)
	GameState.achievements = AchievementRepository.new(SAVES + "/conquistas.json")
	GameState.bestiary = BestiaryRepository.new(SAVES + "/criaturas.json")
	DirAccess.make_dir_recursive_absolute(SAVES)


func after_each() -> void:
	Engine.time_scale = 1.0
	GameState.reset()
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)
	GameState.achievements = AchievementRepository.new(GameState.ACHIEVEMENTS_FILE)
	GameState.bestiary = BestiaryRepository.new(GameState.BESTIARY_FILE)
	for file: String in DirAccess.get_files_at(SAVES):
		DirAccess.remove_absolute(SAVES.path_join(file))
	DirAccess.remove_absolute(SAVES)


func _open(id: String, hero: String) -> Room:
	GameState.begin(load("res://data/heroes/%s.tres" % hero), load("res://data/modes/isekai_raiz.tres"))
	return _enter(id)


func _enter(id: String) -> Room:
	var room: Room = WorldRooms.quiet(id)
	add_child_autofree(room)
	return room


func _point(room: Room, id: String) -> ExaminePoint:
	return room.get_node("ExaminePoints/" + id)


func _list(room: Room, screen: String) -> RowList:
	return room.get_node("Props/Campfire/%s/Panel/List" % screen)


func _press(node: Node, action: StringName) -> void:
	var event := InputEventAction.new()
	event.action = action
	event.pressed = true
	node.call("_unhandled_input", event)


## Passa a conversa que estiver aberta ou para abrir.
func _finish_talk(room: Room) -> void:
	var interface: DialogueUI = room.get_node("DialogueUI")
	Engine.time_scale = FAST
	await wait_until(func() -> bool: return interface.is_playing, TALK_TIMEOUT)
	assert_true(interface.is_playing, "ninguém falou nada")
	while interface.is_playing:
		_press(interface, &"interact")
	await wait_process_frames(2)
	assert_false(room.hero.is_busy())


func test_each_hero_opens_only_his_own_route(params: Array = use_parameters(ROUTES)) -> void:
	var owner_id: String = params[0]
	var room_id: String = params[1]
	var point: String = params[2]
	var exit: String = "Exits/" + params[4]
	for hero: StringName in WorldRooms.HEROES:
		if hero != owner_id:
			var closed := _open(room_id, hero)
			assert_not_null(_point(closed, point).data, "%s só comenta" % hero)
			assert_false((closed.get_node(exit) as RoomExit).monitoring)
	var room := _open(room_id, owner_id)
	assert_eq(_point(room, point).action, params[3])
	_point(room, point).used.emit()
	await _finish_talk(room)
	assert_true((room.get_node(exit) as RoomExit).monitoring)
	assert_true(GameState.progress.is_cleared(params[5]))
	var again := _enter(room_id)
	assert_false(_point(again, point).is_active, "continua aberto na volta")
	assert_true((again.get_node(exit) as RoomExit).monitoring)


func test_opened_gate_looks_the_same_on_the_way_back(params: Array = use_parameters(MOVING_PARTS)) -> void:
	var room := _open(params[1], params[0])
	_point(room, params[2]).used.emit()
	await _finish_talk(room)
	var again := _enter(params[1])
	var part: Node3D = room.get_node("Props/" + params[3])
	var part_again: Node3D = again.get_node("Props/" + params[3])
	assert_almost_eq(part.position, part_again.position, Vector3.ONE * 0.01)
	assert_almost_eq(part.rotation, part_again.rotation, Vector3.ONE * 0.01)


func test_each_hero_learns_in_his_own_room_once(params: Array = use_parameters(LESSONS)) -> void:
	var id: String = "room_1e_" + params[0]
	var room := _open(id, params[0])
	_point(room, params[1]).used.emit()
	await _finish_talk(room)
	var skill: SkillData = GameState.hero.battle.later_skills[0]
	assert_true(skill in GameState.progress.known_skills(), skill.display_name)
	# Quem já saiu da 1A com quatro habilidades troca uma na fogueira.
	var had_room: bool = GameState.hero.battle.skills.size() < GameState.CONFIG.equipped_limit
	assert_eq(GameState.progress.is_equipped(skill), had_room, skill.display_name)
	assert_true(GameState.progress.can_fuse(GameState.hero.battle.fusions[0]), "já dá para fundir na fogueira")
	assert_false(_point(_enter(id), params[1]).is_active)


func test_way_back_leads_to_where_each_hero_woke_up() -> void:
	for hero: StringName in WorldRooms.HEROES:
		var exit: RoomExit = _open("room_1b", hero).get_node("Exits/Left")
		assert_eq(exit.destination(), WorldRooms.path(GameState.hero.first_room))


func test_chest_pays_once() -> void:
	var room := _open("room_1c", "dodo")
	_point(room, "Chest").used.emit()
	await _finish_talk(room)
	assert_eq(GameState.progress.coins, 16)
	assert_false(_point(_enter("room_1c"), "Chest").is_active)


func test_campfire_heals_by_the_mode_and_becomes_the_way_back() -> void:
	assert_eq(GameState.progress.camp, &"")
	var room := _open("room_1f", "daniel")
	assert_eq(GameState.progress.camp, &"room_1f", "chegar já vale")
	assert_not_null(room.get_node_or_null("Spawns/%s" % SceneRouter.CAMP_SPAWN))
	GameState.progress.life = 1.0
	_point(room, "Fire").used.emit()
	assert_true(room.hero.is_busy())
	_press(_list(room, "CampfireMenu"), &"interact")
	await _finish_talk(room)
	assert_almost_eq(GameState.progress.life, GameState.progress.stats.life * 0.7, 0.01)


func test_leaving_the_campfire_changes_nothing() -> void:
	var room := _open("room_1f", "daniel")
	GameState.progress.life = 1.0
	_point(room, "Fire").used.emit()
	_press(_list(room, "CampfireMenu"), &"ui_cancel")
	await wait_process_frames(2)
	assert_false(room.hero.is_busy())
	assert_eq(GameState.progress.life, 1.0)


func test_binga_fuses_and_changes_the_build_at_the_campfire() -> void:
	var room := _open("room_1f", "binga")
	GameState.record_arrival("res://scenes/world/room_1f.tscn", &"Camp")
	var progress: HeroProgress = GameState.progress
	var result: SkillData = GameState.hero.battle.fusions[0].result
	progress.learn(load("res://data/skills/poca.tres"))
	_point(room, "Fire").used.emit()
	var menu: RowList = _list(room, "CampfireMenu")
	_press(menu, &"move_down")
	_press(menu, &"interact")
	var skills: RowList = _list(room, "SkillsUI")
	assert_true(skills.is_visible_in_tree())
	assert_false(menu.is_visible_in_tree())
	for i: int in 4:
		_press(skills, &"move_down")
	_press(skills, &"interact")
	assert_true(result in progress.known_skills(), "criou")
	var interface: DialogueUI = room.get_node("DialogueUI")
	Engine.time_scale = FAST
	await wait_until(func() -> bool: return interface.is_playing, 5.0)
	while interface.is_playing:
		_press(interface, &"interact")
	await wait_process_frames(2)
	assert_true(skills.is_visible_in_tree(), "volta para a lista")
	assert_true(room.hero.is_busy())
	_press(skills, &"interact")
	assert_false(progress.is_equipped(result), "não cabe")
	_press(skills, &"move_up")
	_press(skills, &"interact")
	_press(skills, &"move_down")
	_press(skills, &"interact")
	assert_true(progress.is_equipped(result), "trocou pela que saiu")
	_press(skills, &"ui_cancel")
	assert_true(menu.is_visible_in_tree())
	_press(menu, &"ui_cancel")
	await wait_process_frames(2)
	assert_false(room.hero.is_busy())
	var saved := HeroProgress.new(GameState.hero.battle, GameState.CONFIG)
	saved.restore(GameState.read_save(&"binga").data.progress)
	assert_true(result in saved.stats.skills, "ficou no save")


func test_a_node_lit_at_the_campfire_stays_in_the_save() -> void:
	var room := _open("room_1f", "binga")
	GameState.record_arrival("res://scenes/world/room_1f.tscn", &"Camp")
	GameState.progress.level = 2
	GameState.progress.carry(null)
	_point(room, "Fire").used.emit()
	var menu: RowList = _list(room, "CampfireMenu")
	_press(menu, &"move_down")
	_press(menu, &"move_down")
	assert_eq((room.get_node("Props/Campfire/CampfireMenu/Panel/Details") as Label).text, CampfireMenu.NODE_READY)
	_press(menu, &"interact")
	var tree: TreeUI = room.get_node("Props/Campfire/TreeUI")
	assert_true(tree.visible)
	_press(tree, &"interact")
	_press(tree, &"ui_cancel")
	assert_true(menu.is_visible_in_tree(), "volta para a fogueira")
	_press(menu, &"ui_cancel")
	await wait_process_frames(2)
	assert_false(room.hero.is_busy())
	var saved := HeroProgress.new(GameState.hero.battle, GameState.CONFIG)
	saved.restore(GameState.read_save(&"binga").data.progress)
	assert_eq(saved.tree.points(), 0)
	assert_eq(saved.tree.lit_nodes().size(), 1)


func test_missing_ingredient_shows_as_unknown() -> void:
	var room := _open("room_1f", "binga")
	_point(room, "Fire").used.emit()
	_press(_list(room, "CampfireMenu"), &"move_down")
	_press(_list(room, "CampfireMenu"), &"interact")
	var texts: Array = _list(room, "SkillsUI").get_children().map(func(label: Label) -> String: return label.text)
	assert_true("  ??? + Faísca" in texts, str(texts))
	_press(_list(room, "SkillsUI"), &"ui_cancel")
	_press(_list(room, "CampfireMenu"), &"ui_cancel")


func test_shop_sells_until_the_coins_end() -> void:
	var room := _open("room_1f", "binga")
	var shop: ShopUI = room.get_node("ShopUI")
	var potion: ItemData = load("res://data/items/pocao.tres")
	GameState.progress.items[potion] = 0
	GameState.progress.coins = potion.price * 2 + 1
	GameState.progress.clear(&"1f_cogu")
	_point(room, "Vendor").used.emit()
	assert_true(shop.visible)
	assert_true(room.hero.is_busy())
	for i: int in 3:
		_press(shop, &"interact")
	assert_eq(GameState.progress.items[potion], 2)
	assert_eq(GameState.progress.coins, 1)
	_press(shop, &"move_up")
	_press(shop, &"interact")
	await wait_process_frames(2)
	assert_false(shop.visible)
	assert_false(room.hero.is_busy())


func test_every_room_can_be_reached_and_leads_to_the_boss() -> void:
	var seen: Array[String] = []
	for hero: StringName in WorldRooms.HEROES:
		seen.append(String((load("res://data/heroes/%s.tres" % hero) as HeroData).first_room))
	for id: String in seen:
		for exit: RoomExit in _enter(id).get_node("Exits").get_children():
			var target: String = exit.destination().get_file().get_basename()
			if target not in seen:
				seen.append(target)
	seen.sort()
	var all: Array[String] = WorldRooms.HALF_SIZES.keys()
	assert_eq(seen, all)


## Espalha a partir de cada chegada, em passos de meia unidade, e vê aonde dá para ir andando.
func test_everything_can_be_reached_on_foot(id: String = use_parameters(WorldRooms.rooms())) -> void:
	var room := _open(id, "binga")
	await wait_physics_frames(2)
	for spawn: Marker3D in room.get_node("Spawns").get_children():
		var reached: Array[Vector3] = _walk_from(room, spawn.position)
		for point: ExaminePoint in room.get_node("ExaminePoints").get_children():
			var is_near: Callable = func(spot: Vector3) -> bool: return spot.distance_to(point.position) < point.radius
			assert_true(reached.any(is_near), "%s até %s" % [spawn.name, point.name])
		for other: Marker3D in room.get_node("Spawns").get_children():
			var is_there: Callable = func(spot: Vector3) -> bool: return spot.distance_to(other.position) < 1.0
			assert_true(reached.any(is_there), "%s até %s" % [spawn.name, other.name])


func _walk_from(room: Room, start: Vector3) -> Array[Vector3]:
	const STEP: float = 0.5
	var reached: Array[Vector3] = [start]
	var seen: Dictionary[Vector2i, bool] = {Vector2i.ZERO: true}
	var cells: Array[Vector2i] = [Vector2i.ZERO]
	# A lista cresce enquanto é percorrida.
	for cell: Vector2i in cells:
		for side: Vector2i in [Vector2i.LEFT, Vector2i.RIGHT, Vector2i.UP, Vector2i.DOWN]:
			var from := Transform3D(Basis.IDENTITY, start + Vector3(cell.x, 0.0, cell.y) * STEP)
			var next: Vector2i = cell + side
			if not seen.has(next) and not room.hero.test_move(from, Vector3(side.x, 0.0, side.y) * STEP):
				seen[next] = true
				cells.append(next)
				reached.append(start + Vector3(next.x, 0.0, next.y) * STEP)
	return reached
