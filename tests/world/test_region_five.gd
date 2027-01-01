extends GutTest
## O que é próprio da região 5: passagem do espelho, cenário de batalha, fogueira, mural, a Ala da Guarda e as três entradas.

const SAVES: String = "user://test_region_five_saves"
const CASTLE_STAGE: String = "res://scenes/battle/battle_castelo.tscn"
const THRONE_STAGE: String = "res://scenes/battle/battle_trono.tscn"
const LINE: Array[String] = ["room_5a", "room_5e", "room_5f", "room_5g", "room_5h", "room_5i", "room_5j"]
const NOTES: int = 8
## Herói, ponto da entrada na 5A, verbo, sala, objeto da lição e habilidade.
const ROUTES: Array[Array] = [
	["dodo", "Gate", "Empurrar", "room_5b", "Counter", &"professor_titular"],
	["serginho", "Gate", "Empilhar", "room_5b", "Counter", &"fim_de_expediente"],
	["pedro", "Gate", "Levantar", "room_5b", "Counter", &"ate_a_falha"],
	["binga", "Furnace", "Queimar", "room_5c", "Boiler", &"completa_ai"],
	["rael", "Furnace", "Serrar", "room_5c", "Boiler", &"deu_match"],
	["anderson", "Furnace", "Pingar óleo", "room_5c", "Boiler", &"coquetel_cmyk"],
	["daniel", "Crypt", "Mandar o espírito", "room_5d", "Drawer", &"conta_smurf"],
	["gustavo", "Crypt", "Atirar", "room_5d", "Drawer", &"flecha_perdida"],
	["mauricio", "Crypt", "Intimar", "room_5d", "Drawer", &"pena_perpetua"],
]
const WAYS: Array[String] = ["Gate", "Furnace", "Crypt"]
## Sala, nome do gigante nela, luta e inimigo.
const GIANTS: Array[Array] = [
	["room_5a", "Stoker", &"5a_fornalheiro", &"fornalheiro"],
	["room_5e", "Devourer", &"5e_devorador", &"devorador_de_curriculos"],
	["room_5g", "Superintendent", &"5g_superintendente", &"superintendente_do_abismo"],
]
const FAST: float = 20.0
const TALK_TIMEOUT: float = 30.0


func before_each() -> void:
	# Nada aqui grava no save de verdade.
	GameState.saves = SaveRepository.new(SAVES)
	GameState.achievements = AchievementRepository.new(SAVES + "/conquistas.json")
	GameState.bestiary = BestiaryRepository.new(SAVES + "/criaturas.json")
	DirAccess.make_dir_recursive_absolute(SAVES)
	_begin(&"binga")


func after_each() -> void:
	Engine.time_scale = 1.0
	GameState.reset()
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)
	GameState.achievements = AchievementRepository.new(GameState.ACHIEVEMENTS_FILE)
	GameState.bestiary = BestiaryRepository.new(GameState.BESTIARY_FILE)
	for file: String in DirAccess.get_files_at(SAVES):
		DirAccess.remove_absolute(SAVES.path_join(file))
	DirAccess.remove_absolute(SAVES)


func _begin(hero: StringName) -> void:
	GameState.begin(load("res://data/heroes/%s.tres" % hero), load("res://data/modes/aventura.tres"))


## Como no jogo, com as saídas ligadas.
func _open(id: String) -> Room:
	var room: Room = (load(WorldRooms.path(id)) as PackedScene).instantiate()
	add_child_autofree(room)
	return room


func test_mirror_becomes_a_way_only_after_the_rival() -> void:
	var closed := _open("room_4g")
	assert_false((closed.get_node("Exits/Castle") as RoomExit).monitoring)
	assert_true((closed.get_node("ExaminePoints/Mirror") as ExaminePoint).is_active)
	assert_true((closed.get_node("Props/CastleGate/BarMirror") as Node3D).visible)
	GameState.progress.clear(&"4g_rival")
	var open := _open("room_4g")
	var exit: RoomExit = open.get_node("Exits/Castle")
	assert_true(exit.monitoring)
	assert_eq(exit.destination(), WorldRooms.path("room_5a"))
	assert_false((open.get_node("ExaminePoints/Mirror") as ExaminePoint).is_active)
	assert_false((open.get_node("Props/CastleGate/BarMirror") as Node3D).visible, "agora ele mostra o castelo")


func test_rooms_are_connected_both_ways() -> void:
	for i: int in LINE.size():
		var room := _open(LINE[i])
		var left: RoomExit = room.get_node("Exits/Left")
		var before: String = LINE[i - 1] if i > 0 else "room_4g"
		assert_eq(left.destination(), WorldRooms.path(before), LINE[i])
		assert_not_null(_open(before).get_node_or_null("Spawns/%s" % left.target_spawn), LINE[i])
		# Da Ala da Guarda em diante, a porta fica na parede do fundo.
		if i < LINE.size() - 1:
			var ways: Array[String] = ["Right", "General", "Inner", "Throne"]
			var place: int = ways.find_custom(func(way: String) -> bool: return room.has_node("Exits/" + way))
			assert_eq((room.get_node("Exits/" + ways[place]) as RoomExit).destination(), WorldRooms.path(LINE[i + 1]), LINE[i])


func test_battles_in_the_castle_use_its_scenery() -> void:
	assert_true(ResourceLoader.exists(CASTLE_STAGE))
	for id: String in LINE + (["room_5b", "room_5c", "room_5d"] as Array[String]):
		assert_eq(_open(id).battle_stage, THRONE_STAGE if id == "room_5j" else CASTLE_STAGE, id)
	assert_true(ResourceLoader.exists(THRONE_STAGE))


func test_camp_is_between_the_two_wings() -> void:
	var room := _open("room_5f")
	assert_eq(GameState.progress.camp, &"room_5f")
	assert_not_null(room.get_node_or_null("Spawns/%s" % SceneRouter.CAMP_SPAWN))
	assert_true((room.get_node("ExaminePoints/Vendor") as ExaminePoint).used.has_connections())
	assert_not_null(_open("room_5h").get_node_or_null("Spawns/%s" % SceneRouter.CAMP_SPAWN), "outra na porta do general")
	for id: String in ["room_5e", "room_5g"]:
		assert_null(_open(id).get_node_or_null("Props/Campfire"), id)
	# As três do caminho e o Superintendente, que é opcional.
	assert_eq(_open("room_5g").get_node("Encounters").get_child_count(), 4)


func test_giants_fight_only_when_challenged(giant: Array = use_parameters(GIANTS)) -> void:
	var room := _open(giant[0])
	var point: ExaminePoint = room.get_node("ExaminePoints/%s" % giant[1])
	var encounter: Encounter = room.get_node("Encounters/%s" % giant[1])
	assert_eq(encounter.id, giant[2])
	assert_eq(encounter.enemies[0].id, giant[3])
	assert_eq(encounter.wake_point, point, "não basta passar perto")
	assert_eq(encounter.patrol_range, 0.0)
	assert_true(point.used.has_connections())
	for hero: StringName in WorldRooms.HEROES:
		for line: DialogueLine in encounter.challenge.lines_for(hero):
			assert_ne(line.text_for(hero), "", "%s sem fala" % hero)
	GameState.progress.clear(giant[2])
	var quiet := _open(giant[0])
	assert_false((quiet.get_node("ExaminePoints/%s" % giant[1]) as ExaminePoint).is_active, "vencido, não chama mais")


func test_board_talks_every_time() -> void:
	var room := _open("room_5f")
	var interface: DialogueUI = room.get_node("DialogueUI")
	for time: int in 2:
		(room.get_node("ExaminePoints/Notes") as ExaminePoint).used.emit()
		assert_true(interface.is_playing, "vez %d" % (time + 1))
		var event := InputEventAction.new()
		event.action = &"interact"
		event.pressed = true
		while interface.is_playing:
			interface.call("_unhandled_input", event)
		await wait_process_frames(2)
		assert_false(room.hero.is_busy())


func test_board_has_the_notes_of_the_other_eight(hero: StringName = use_parameters(WorldRooms.HEROES)) -> void:
	var board: DialogueData = load("res://data/dialogues/5f_mural.tres")
	var own: String = (load("res://data/heroes/%s.tres" % hero) as HeroData).display_name.get_slice(" ", 0)
	# A primeira fala apresenta o mural e a última é o comentário do herói.
	var notes: Array = board.lines_for(hero).slice(1, -1)
	assert_eq(notes.size(), NOTES)
	for note: DialogueLine in notes:
		assert_false(note.text_for(hero).begins_with(own + ":"), note.text_for(hero))


func test_general_door_opens_after_the_manager() -> void:
	var closed := _open("room_5g")
	assert_false((closed.get_node("Exits/General") as RoomExit).monitoring)
	assert_true((closed.get_node("Props/GeneralGate/BarDoor") as Node3D).visible)
	GameState.progress.clear(&"5g_gerente")
	var open := _open("room_5g")
	var exit: RoomExit = open.get_node("Exits/General")
	assert_true(exit.monitoring)
	assert_eq(exit.destination(), WorldRooms.path("room_5h"))
	assert_false((open.get_node("Props/GeneralGate/BarDoor") as Node3D).visible)


func test_each_hero_meets_the_own_general_in_the_own_room(hero: StringName = use_parameters(WorldRooms.HEROES)) -> void:
	_begin(hero)
	var room := _open("room_5h")
	await wait_process_frames(2)
	var foes: Array[EnemyData] = (room.get_node("Encounters/General") as Encounter).enemies
	assert_eq(foes.size(), 1)
	assert_true(foes[0].is_boss)
	var used: Array[String] = []
	for other: StringName in WorldRooms.HEROES:
		if other != hero:
			_begin(other)
			used.append((_open("room_5h").get_node("Encounters/General") as Encounter).enemies[0].display_name)
	assert_does_not_have(used, foes[0].display_name, "um general por herói")
	var decor: Node = room.get_node("Props/Decor")
	assert_eq(decor.get_child_count(), 1)
	assert_eq(decor.get_child(0).name, hero)
	assert_gt(decor.get_child(0).get_child_count(), 2)


func _point(room: Room, id: String) -> ExaminePoint:
	return room.get_node("ExaminePoints/" + id)


## Com a pergunta do final na tela, ou já a caminho dele, o herói continua parado.
func _finish_talk(room: Room, is_free: bool = true) -> void:
	var interface: DialogueUI = room.get_node("DialogueUI")
	Engine.time_scale = FAST
	await wait_until(func() -> bool: return interface.is_playing, TALK_TIMEOUT)
	assert_true(interface.is_playing, "ninguém falou nada")
	var event := InputEventAction.new()
	event.action = &"interact"
	event.pressed = true
	while interface.is_playing:
		interface.call("_unhandled_input", event)
	await wait_process_frames(2)
	assert_eq(room.hero.is_busy(), not is_free)


func test_each_hero_opens_one_way_and_learns_there(params: Array = use_parameters(ROUTES)) -> void:
	GameState.begin(load("res://data/heroes/%s.tres" % params[0]), load("res://data/modes/aventura.tres"))
	var yard: Room = WorldRooms.quiet("room_5a")
	add_child_autofree(yard)
	for way: String in WAYS:
		assert_eq(_point(yard, way).data == null, way == params[1], way)
		assert_false((yard.get_node("Exits/" + way) as RoomExit).monitoring, way)
	assert_eq(_point(yard, params[1]).action, params[2])
	_point(yard, params[1]).used.emit()
	await _finish_talk(yard)
	var exit: RoomExit = yard.get_node("Exits/" + params[1])
	assert_true(exit.monitoring)
	assert_eq(exit.destination(), WorldRooms.path(params[3]))
	var again: Room = WorldRooms.quiet("room_5a")
	add_child_autofree(again)
	assert_true((again.get_node("Exits/" + params[1]) as RoomExit).monitoring, "continua aberta na volta")
	assert_eq((again.get_node("Props/Door%s/Door" % params[1]) as Sprite3D).frame, DoorOpening.OPEN_FRAME)
	var room: Room = WorldRooms.quiet(params[3])
	add_child_autofree(room)
	assert_not_null(yard.get_node_or_null("Spawns/%s" % (room.get_node("Exits/Left") as RoomExit).target_spawn))
	_point(room, params[4]).used.emit()
	await _finish_talk(room)
	var known: Array = GameState.progress.known_skills().map(func(skill: SkillData) -> StringName: return skill.id)
	assert_true(params[5] in known)
	var back: Room = WorldRooms.quiet(params[3])
	add_child_autofree(back)
	assert_false(_point(back, params[4]).is_active, "a lição é uma só")


func _is_open(room: Room, exit: String) -> bool:
	return (room.get_node("Exits/" + exit) as RoomExit).monitoring


func test_antechamber_opens_after_the_general() -> void:
	assert_false(_is_open(_open("room_5h"), "Inner"))
	GameState.progress.clear(&"5h_general")
	var room := _open("room_5h")
	assert_true(_is_open(room, "Inner"))
	assert_false((room.get_node("Props/InnerGate/BarDoor") as Node3D).visible)
	assert_not_null(_open("room_5i").get_node_or_null("Spawns/%s" % SceneRouter.CAMP_SPAWN), "última fogueira")


func test_throne_opens_after_the_badge_without_leaving_the_room() -> void:
	var room: Room = WorldRooms.quiet("room_5i")
	add_child_autofree(room)
	assert_false(_is_open(room, "Throne"))
	assert_true(_point(room, "Throne").is_active)
	_point(room, "Files").used.emit()
	await _finish_talk(room)
	assert_true(GameState.progress.is_cleared(&"5i_cracha"))
	assert_true(_is_open(room, "Throne"))
	assert_false(_point(room, "Throne").is_active)
	assert_true(_is_open(_open("room_5i"), "Throne"), "continua aberta na volta")


func test_each_hero_meets_the_king_with_the_own_offer(hero: StringName = use_parameters(WorldRooms.HEROES)) -> void:
	_begin(hero)
	var king: Encounter = _open("room_5j").get_node("Encounters/King")
	assert_eq(king.enemies, [load("res://data/enemies/rei_%s.tres" % hero)] as Array[EnemyData])


func test_the_throne_is_his_until_he_loses() -> void:
	var before := _open("room_5j")
	assert_false(_point(before, "God").is_active)
	await wait_process_frames(2)
	assert_eq(before.get_node("Props/Finale").get_child_count(), 0)
	GameState.progress.clear(&"5j_rei")
	var after := _open("room_5j")
	assert_true(_point(after, "God").is_active)
	await wait_process_frames(2)
	assert_eq(after.get_node("Props/Finale").get_child_count(), 4, "o Expedito, o Deus, a encomenda e o que ficou no caminho")
	assert_false((after.get_node("Props/Finale/Gift") as Node3D).visible, "ninguém mandou nada")
	assert_eq(after.get_node("Encounters").get_child_count(), 0)


## Aperta para baixo e confirma até a resposta pedida.
func _choose(room: Room, index: int, is_free: bool = false) -> void:
	var interface: ChoiceUI = room.get_node("ChoiceUI")
	await wait_until(func() -> bool: return interface.visible, TALK_TIMEOUT)
	(interface.get_node("Panel/List") as RowList).chosen.emit(index)
	await _finish_talk(room, is_free)


func test_the_choice_leads_to_the_ending(params: Array = use_parameters([["dodo", 0, &"voltar"], ["rael", 1, &"ficar"]])) -> void:
	_begin(params[0])
	GameState.progress.clear(&"5j_rei")
	var room := _open("room_5j")
	var left: Array[EndingData] = []
	(room.get_node("Props/Finale") as Finale).leave = func() -> void: left.append(GameState.ending)
	# Como logo depois da última fala da luta.
	room.closing_ended.emit()
	await _choose(room, params[1])
	assert_eq(left, [load("res://data/endings/%s_%s.tres" % [params[0], params[2]])] as Array[EndingData])
	assert_eq(left[0].id, params[2])


func test_whoever_is_still_thinking_can_ask_again() -> void:
	GameState.progress.clear(&"5j_rei")
	var room := _open("room_5j")
	var left: Array[bool] = []
	(room.get_node("Props/Finale") as Finale).leave = func() -> void: left.append(true)
	_point(room, "God").used.emit()
	await _finish_talk(room, false)
	await _choose(room, 2, true)
	assert_eq(left, [] as Array[bool])
	assert_false(room.hero.is_busy())
	_point(room, "God").used.emit()
	await _finish_talk(room, false)
	await _choose(room, 0)
	assert_eq(left, [true] as Array[bool])


func test_the_parcel_reaches_its_owner_once() -> void:
	GameState.progress.clear(&"5f_cogu")
	GameState.progress.clear(&"5j_rei")
	var room := _open("room_5j")
	var left: Array[bool] = []
	(room.get_node("Props/Finale") as Finale).leave = func() -> void: left.append(true)
	room.closing_ended.emit()
	await _finish_talk(room, false)
	assert_true(GameState.progress.is_cleared(&"5j_pocao"))
	assert_true((room.get_node("Props/Finale/Gift") as Node3D).visible)
	await _choose(room, 0)
	assert_eq(left, [true] as Array[bool])
	assert_true((_open("room_5j").get_node("Props/Finale/Gift") as Node3D).visible, "continua com ele")
