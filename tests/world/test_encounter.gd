extends GutTest
## Encontros do mapa: somem depois de vencidos, e fugir devolve o herói afastado.

## Sala, nome da criatura nela, luta e inimigo.
const CREATURES: Array[Array] = [
	["room_1b", "Boulder", &"1b_pedregulho", &"pedregulho_aposentado"],
	["room_2b", "Proctor", &"2b_fiscal", &"fiscal_de_prova"],
	["room_2c", "Textbook", &"2c_apostila", &"apostila_faminta"],
	["room_3a", "Lizard", &"3a_calango", &"calango_turbinado"],
	["room_3c", "Sludge", &"3c_borra", &"borra_do_tanque"],
	["room_4a", "Broker", &"4a_despachante", &"despachante_do_alem"],
	["room_4b", "MemoryThief", &"4b_ladrao", &"ladrao_de_lembrancas"],
]


func after_each() -> void:
	GameState.reset()


func _open(id: String) -> Room:
	var room: Room = WorldRooms.quiet(id)
	add_child_autofree(room)
	return room


func test_defeated_encounter_does_not_come_back() -> void:
	GameState.progress.clear(&"1c_lobo")
	var room := _open("room_1c")
	await wait_physics_frames(2)
	assert_null(room.get_node_or_null("Encounters/Wolf"))
	assert_not_null(room.get_node_or_null("Encounters/Crow"))


func test_fleeing_moves_the_hero_away() -> void:
	var room := _open("room_1b")
	await wait_physics_frames(2)
	var request := BattleRequest.new([], "", Vector3(2.0, 0.0, 1.5))
	request.encounter_position = Vector3(3.5, 0.0, 1.5)
	room.resume_after_battle(request, Battle.Outcome.FLED)
	assert_almost_eq(room.hero.position.x, -0.5, 0.2)
	room.resume_after_battle(request, Battle.Outcome.VICTORY)
	assert_almost_eq(room.hero.position.x, 2.0, 0.01)


func test_there_is_room_to_avoid_every_encounter() -> void:
	for id: String in WorldRooms.HALF_SIZES:
		var room := _open(id)
		await wait_physics_frames(2)
		for encounter: Encounter in room.get_node("Encounters").get_children():
			var has_way: bool = false
			for z: int in range(-3, 6):
				var spot := Vector3(encounter._origin.x, 0.0, z)
				var is_far: bool = absf(z - encounter._origin.z) > 2.0
				if is_far and not room.hero.test_move(Transform3D(Basis.IDENTITY, spot), Vector3.ZERO):
					has_way = true
			assert_true(has_way, encounter.name)
		# As salas dividem o mesmo mundo: uma de cada vez, senão os móveis se somam.
		room.free()


func test_encounter_ids_are_unique() -> void:
	var seen: Array[StringName] = []
	for id: String in WorldRooms.HALF_SIZES:
		for encounter: Encounter in _open(id).get_node("Encounters").get_children():
			assert_false(encounter.id in seen, encounter.id)
			seen.append(encounter.id)


func _hero_with(cleared: Array[StringName]) -> void:
	GameState.begin(load("res://data/heroes/dodo.tres"), load("res://data/modes/aventura.tres"))
	for id: StringName in cleared:
		GameState.progress.clear(id)


func test_minotaur_guards_the_way_out() -> void:
	var room := _open("room_1g")
	assert_eq((room.get_node("Exits/Right") as RoomExit).guard, room.get_node("Encounters/Minotaur"))
	_hero_with([&"1g_minotauro"])
	var free_room := _open("room_1g")
	await wait_physics_frames(2)
	assert_false(is_instance_valid((free_room.get_node("Exits/Right") as RoomExit).guard), "vencido, deixa passar")


func test_dragon_sleeps_until_the_hero_pokes_it() -> void:
	var room := _open("room_1d")
	var dragon: Encounter = room.get_node("Encounters/Dragon")
	assert_eq(dragon.wake_point, room.get_node("ExaminePoints/Dragon"))
	assert_true(dragon.wake_point.used.has_connections())
	_hero_with([&"1d_dragao"])
	var quiet_room := _open("room_1d")
	assert_false((quiet_room.get_node("ExaminePoints/Dragon") as ExaminePoint).is_active)


func test_creatures_fight_only_when_challenged(creature: Array = use_parameters(CREATURES)) -> void:
	var room := _open(creature[0])
	var point: ExaminePoint = room.get_node("ExaminePoints/%s" % creature[1])
	var encounter: Encounter = room.get_node("Encounters/%s" % creature[1])
	assert_eq(encounter.id, creature[2])
	assert_eq(encounter.enemies[0].id, creature[3])
	assert_eq(encounter.wake_point, point, "não basta passar perto")
	assert_eq(encounter.patrol_range, 0.0)
	for hero: StringName in WorldRooms.HEROES:
		for line: DialogueLine in encounter.challenge.lines_for(hero):
			assert_ne(line.text_for(hero), "", "%s sem fala" % hero)
	_hero_with([creature[2]])
	var quiet := _open(creature[0])
	assert_false((quiet.get_node("ExaminePoints/%s" % creature[1]) as ExaminePoint).is_active, "vencida, não chama mais")


func test_hydra_guards_the_chest() -> void:
	var guarded := _open("room_1i")
	assert_not_null((guarded.get_node("ExaminePoints/Chest") as ExaminePoint).data, "só comenta")
	_hero_with([&"1i_hidra"])
	var open := _open("room_1i")
	assert_null((open.get_node("ExaminePoints/Chest") as ExaminePoint).data, "agora abre")


func test_every_sheet_stands_on_the_ground() -> void:
	for id: String in ["gosma_de_musgo", "dragao_da_reserva", "minotauro_perdido", "hidra_do_lago", "fornalheiro", "devorador_de_curriculos", "superintendente_do_abismo", "pedregulho_aposentado", "apostila_faminta", "fiscal_de_prova", "borra_do_tanque", "calango_turbinado", "despachante_do_alem", "ladrao_de_lembrancas"]:
		var sheet: Texture2D = (load("res://data/enemies/%s.tres" % id) as EnemyData).battle_sheet
		var frame := Rect2i(0, 0, sheet.get_width() / FrameSet.of_enemy(sheet).count, sheet.get_height())
		var used: Rect2i = sheet.get_image().get_region(frame).get_used_rect()
		var foot: float = sheet.get_height() * 0.5 + BattleUnit.foot_offset(sheet).y - used.end.y
		# A poça da Hidra desce um pouco além do pé, mas cabe na margem do quadro.
		assert_almost_eq(foot, 0.0, float(BattleUnit.FOOT_MARGIN), id)


## Vencer o vigia com o pé na saída não pode deixar o herói parado dentro dela.
func test_hero_returns_in_front_of_the_guarded_exit() -> void:
	_hero_with([&"1g_minotauro"])
	var room := _open("room_1g")
	await wait_physics_frames(2)
	var way_out: RoomExit = room.get_node("Exits/Right")
	var enemies: Array[EnemyData] = [load("res://data/enemies/minotauro_perdido.tres")]
	var request := BattleRequest.new(enemies, room.scene_file_path, Vector3(18.3, 0, 0.6))
	request.encounter_position = way_out.global_position
	request.is_at_exit = true
	room.resume_after_battle(request, Battle.Outcome.VICTORY)
	assert_lt(room.hero.global_position.x, 17.5)
