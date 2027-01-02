extends GutTest
## Os lugares escondidos: um por região, e qualquer herói abre com a própria habilidade.

const SAVES: String = "user://test_lugares"
const FAST: float = 20.0
const TALK_TIMEOUT: float = 30.0
## Sala e dado de cada um, na ordem do caminho.
const PLACES: Dictionary[String, String] = {
	"room_1i": "marmita", "room_2a": "caderno", "room_3f": "passagem", "room_4a": "senha", "room_5e": "carta",
}
const ACTIONS: Dictionary[String, String] = {
	"binga": "Queimar", "dodo": "Empurrar", "daniel": "Mandar o espírito", "gustavo": "Atirar", "serginho": "Empilhar",
	"rael": "Serrar", "mauricio": "Ler o mandado", "anderson": "Pingar solvente", "pedro": "Levantar",
}
## Cada herói abre um, e todos os lugares são abertos.
const VISITS: Array[Array] = [
	["binga", "room_1i"], ["dodo", "room_2a"], ["daniel", "room_3f"], ["gustavo", "room_4a"], ["serginho", "room_5e"],
	["rael", "room_1i"], ["mauricio", "room_2a"], ["anderson", "room_3f"], ["pedro", "room_4a"],
]
const HERO_RADIUS: float = 0.5


func before_each() -> void:
	GameState.saves = SaveRepository.new(SAVES)
	GameState.achievements = AchievementRepository.new(SAVES + "/conquistas.json")
	GameState.endings = EndingRepository.new(SAVES + "/finais.json")
	DirAccess.make_dir_recursive_absolute(SAVES)


func after_each() -> void:
	Engine.time_scale = 1.0
	GameState.reset()
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)
	GameState.achievements = AchievementRepository.new(GameState.ACHIEVEMENTS_FILE)
	GameState.endings = EndingRepository.new(GameState.ENDINGS_FILE)
	for file: String in DirAccess.get_files_at(SAVES):
		DirAccess.remove_absolute(SAVES.path_join(file))
	DirAccess.remove_absolute(SAVES)


func _begin(hero: String) -> void:
	GameState.begin(load("res://data/heroes/%s.tres" % hero), load("res://data/modes/aventura.tres"))


func _enter(id: String) -> Room:
	var room: Room = WorldRooms.quiet(id)
	add_child_autofree(room)
	return room


func _data(id: String) -> HiddenPlaceData:
	return load("res://data/places/%s.tres" % PLACES[id])


func _point(room: Room) -> ExaminePoint:
	return room.get_node("ExaminePoints/Hidden")


func _place(room: Room) -> HiddenPlace:
	return room.get_node("Props/Hidden")


## Passa a conversa inteira.
func _hear(room: Room) -> void:
	var interface: DialogueUI = room.get_node("DialogueUI")
	Engine.time_scale = FAST
	await wait_until(func() -> bool: return interface.is_playing, TALK_TIMEOUT)
	assert_true(interface.is_playing, "ninguém falou nada")
	var press := InputEventAction.new()
	press.action = &"interact"
	press.pressed = true
	while interface.is_playing:
		interface._unhandled_input(press)
	await wait_process_frames(2)


func test_every_hero_finds_the_way_in(id: String = use_parameters(PLACES.keys())) -> void:
	for hero: String in ACTIONS:
		_begin(hero)
		var room := _enter(id)
		assert_eq(_point(room).action, ACTIONS[hero], hero)
		assert_null(_point(room).data, "%s abre, não só comenta" % hero)
		var lines: Array[DialogueLine] = _data(id).found.lines_for(StringName(hero))
		assert_eq(lines.size(), 3, "o que há, o comentário e as moedas")
		assert_ne(lines[1].text_for(StringName(hero)), "")
		assert_string_contains(lines[2].text, " %d moedas" % _data(id).coins)
		for line: DialogueLine in lines:
			assert_false(line.text_for(StringName(hero)).contains("Expedito"), "ninguém diz de quem é")


func test_opening_pays_once_and_stays_open(params: Array = use_parameters(VISITS)) -> void:
	var id: String = params[1]
	_begin(params[0])
	GameState.record_arrival(WorldRooms.path(id), &"FromLeft")
	var room := _enter(id)
	var thing: Sprite3D = _place(room).get_node("Thing")
	assert_false(thing.visible)
	_point(room).used.emit()
	assert_true(room.hero.is_busy())
	await _hear(room)
	await wait_until(func() -> bool: return not room.hero.is_busy(), TALK_TIMEOUT)
	assert_false(room.hero.is_busy())
	assert_false(thing.visible, "está com ele")
	assert_eq(GameState.progress.coins, _data(id).coins)
	assert_true(_data(id).id in GameState.read_save(StringName(params[0])).data.progress.cleared, "ficou no save")
	assert_eq(_place(room).get_node("Door").frame, 1)
	var again := _enter(id)
	assert_false(_point(again).is_active)
	assert_eq(_place(again).get_node("Door").frame, 1)
	assert_eq(_place(again).get_node("Stage").get_child_count(), _place(room).get_node("Stage").get_child_count())


func test_leaving_in_the_middle_keeps_it_closed() -> void:
	_begin("binga")
	var room := _enter("room_1i")
	_point(room).used.emit()
	var interface: DialogueUI = room.get_node("DialogueUI")
	Engine.time_scale = FAST
	await wait_until(func() -> bool: return interface.is_playing, TALK_TIMEOUT)
	assert_false(GameState.progress.is_cleared(_data("room_1i").id))
	assert_eq(GameState.progress.coins, 0)


func test_two_presses_at_once_open_it_once() -> void:
	_begin("rael")
	var room := _enter("room_2a")
	var uses: Array[bool] = []
	_point(room).used.connect(func() -> void: uses.append(true))
	room.hero.global_position = _point(room).global_position
	await wait_process_frames(3)
	var press := InputEventAction.new()
	press.action = &"interact"
	press.pressed = true
	for i: int in 2:
		(room.get_node("ExamineUI") as ExamineUI)._unhandled_input(press)
	assert_eq(uses, [true] as Array[bool])
	await _hear(room)
	await wait_until(func() -> bool: return not room.hero.is_busy(), TALK_TIMEOUT)
	assert_eq(GameState.progress.coins, _data("room_2a").coins)


## Quem patrulha na frente some durante a cena e volta depois.
func test_nobody_stands_in_front_of_the_scene(id: String = use_parameters(["room_3f", "room_5e"])) -> void:
	_begin("pedro")
	var room := _enter(id)
	var in_front: Array = room.get_node("Encounters").get_children().filter(
		func(foe: Encounter) -> bool: return foe.global_position.z > _place(room).global_position.z + Room.IN_FRONT
	)
	assert_gt(in_front.size(), 0)
	_point(room).used.emit()
	for foe: Encounter in in_front:
		assert_false(foe.visible, foe.name)
	await _hear(room)
	await wait_until(func() -> bool: return not room.hero.is_busy(), TALK_TIMEOUT)
	for foe: Encounter in in_front:
		assert_true(foe.visible, foe.name)


## Ele sai da frente para o lugar aparecer abrindo, e não pode cair numa saída.
func test_stepping_aside_stays_in_the_room(id: String = use_parameters(PLACES.keys())) -> void:
	_begin("binga")
	var room := _enter(id)
	await wait_physics_frames(2)
	var aside: Vector3 = (_place(room).get_node("Aside") as Node3D).global_position
	assert_false(room.hero.test_move(Transform3D(Basis.IDENTITY, aside), Vector3(0, 0, 0.1)), "lugar livre")
	for exit: RoomExit in room.get_node("Exits").get_children():
		var size: Vector3 = ((exit.get_node("Shape") as CollisionShape3D).shape as BoxShape3D).size
		var gap: Vector3 = (aside - exit.global_position).abs() - size / 2.0
		assert_gt(maxf(gap.x, gap.z), HERO_RADIUS, exit.name)


func test_the_last_one_earns_the_achievement() -> void:
	_begin("pedro")
	for id: String in ["room_1i", "room_2a", "room_3f", "room_4a"]:
		GameState.progress.clear(_data(id).id)
	var room := _enter("room_5e")
	assert_false(GameState.achievements.read().has(&"o_que_ficou"))
	_point(room).used.emit()
	await _hear(room)
	await wait_until(func() -> bool: return not room.hero.is_busy(), TALK_TIMEOUT)
	assert_true(GameState.achievements.read().has(&"o_que_ficou"))


func test_the_potion_comes_before_the_five_things() -> void:
	_begin("dodo")
	for id: StringName in [&"5j_rei", &"5f_cogu"]:
		GameState.progress.clear(id)
	for id: String in PLACES:
		GameState.progress.clear(_data(id).id)
	var room := _throne()
	room.closing_ended.emit()
	await _hear(room)
	assert_true(GameState.progress.is_cleared(&"5j_pocao"))
	assert_false(GameState.progress.is_cleared(&"5j_lugares"))
	await _hear(room)
	assert_true(GameState.progress.is_cleared(&"5j_lugares"))


func _throne() -> Room:
	var room := _enter("room_5j")
	(room.get_node("Props/Finale") as Finale).leave = func() -> void: pass
	return room


func _things(room: Room) -> Array:
	return room.get_node("Props/Finale/Things").get_children().filter(func(thing: Sprite3D) -> bool: return thing.visible)


func test_four_things_are_not_enough_at_the_throne() -> void:
	_begin("dodo")
	GameState.progress.clear(&"5j_rei")
	for id: String in PLACES.keys().slice(0, 4):
		GameState.progress.clear(_data(id).id)
	var room := _throne()
	room.closing_ended.emit()
	await wait_process_frames(2)
	assert_true((room.get_node("ChoiceUI") as ChoiceUI).visible, "vai direto para a escolha")
	assert_eq(_things(room).size(), 0)
	assert_false(GameState.progress.is_cleared(&"5j_lugares"))


func test_the_five_things_go_back_to_their_owner_once() -> void:
	_begin("dodo")
	GameState.progress.clear(&"5j_rei")
	for id: String in PLACES:
		GameState.progress.clear(_data(id).id)
	var room := _throne()
	room.closing_ended.emit()
	await _hear(room)
	assert_true(GameState.progress.is_cleared(&"5j_lugares"))
	assert_eq(_things(room).size(), PLACES.size())
	assert_true((room.get_node("ChoiceUI") as ChoiceUI).visible)
	var again := _throne()
	assert_eq(_things(again).size(), PLACES.size(), "continuam com ele")
	again.closing_ended.emit()
	await wait_process_frames(2)
	assert_true((again.get_node("ChoiceUI") as ChoiceUI).visible, "não devolve duas vezes")
