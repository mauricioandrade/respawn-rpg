extends GutTest
## As nove Fichas Trocadas: quem enfrenta quem, o que dizem, e o que muda na luta.

const LIST: SwappedRecordList = preload("res://data/challenges/fichas.tres")
const TEXT_LINES: int = 3


func test_each_hero_opens_the_eight_of_the_others(hero: StringName = use_parameters(WorldRooms.HEROES)) -> void:
	var open: Array[SwappedRecordData] = LIST.open_to(hero)
	assert_eq(open.size(), 8)
	for record: SwappedRecordData in open:
		assert_ne(record.owner, hero)
		assert_gt(record.lives[hero], 0.0, record.id)
		assert_ne(record.taunts.get(hero, ""), "", record.id)
		assert_ne(record.replies.get(hero, ""), "", record.id)


func test_the_owner_is_who_meets_the_general_in_the_campaign() -> void:
	var room: Node = (load(WorldRooms.path("room_5h")) as PackedScene).instantiate()
	var general: Encounter = room.get_node("Encounters/General")
	assert_eq(LIST.items.size(), 9)
	for record: SwappedRecordData in LIST.items:
		assert_eq(general.hero_enemies[record.owner], record.enemy, record.id)
		assert_eq(record.id, StringName("ficha_%s" % record.enemy.id))
		assert_false(record.has_match(record.owner))
	room.free()


func test_every_talk_fits_and_is_said_by_the_right_one() -> void:
	var interface: DialogueUI = (load("res://scenes/ui/dialogue_ui.tscn") as PackedScene).instantiate()
	add_child_autofree(interface)
	var box: DialogueBox = interface.get_node("Box")
	var label: Label = box.get_node("Text")
	var said: Array[String] = []
	for hero: StringName in WorldRooms.HEROES:
		for record: SwappedRecordData in LIST.open_to(hero):
			var lines: Array[DialogueLine] = record.talk_for(hero).lines_for(hero)
			assert_eq(lines.size(), 2)
			assert_eq(lines[0].speaker.display_name, record.enemy.display_name)
			assert_null(lines[1].speaker, "a resposta é do herói")
			for line: DialogueLine in lines:
				assert_does_not_have(said, line.text)
				said.append(line.text)
				box.show_hero(load("res://data/heroes/%s.tres" % hero), false, line.text)
				assert_lte(label.get_line_count(), TEXT_LINES, line.text)
	assert_eq(said.size(), 144)


func test_the_moves_are_the_same_and_the_campaign_is_untouched() -> void:
	for record: SwappedRecordData in LIST.items:
		var life: float = record.enemy.life
		var opening: String = record.enemy.phases[0].announcement
		var half: String = record.enemy.phases[1].announcement
		for hero: StringName in record.lives:
			var foe: EnemyData = record.enemy_for(hero)
			assert_eq(foe.id, record.enemy.id, "a mesma página do livro")
			assert_eq(foe.life, record.lives[hero])
			assert_eq(foe.attack, record.enemy.attack)
			for i: int in foe.phases.size():
				assert_eq(foe.phases[i].moves, record.enemy.phases[i].moves)
			assert_eq(foe.phases[0].announcement, "")
			assert_eq(foe.phases[1].announcement, record.half_life_line if record.half_life_line != "" else half)
		assert_eq(record.enemy.life, life)
		assert_eq(record.enemy.phases[0].announcement, opening)
		assert_eq(record.enemy.phases[1].announcement, half)


## Contra os outros, ninguém chama pelo nome do dono.
func test_no_general_calls_the_owner_in_a_swapped_fight() -> void:
	for record: SwappedRecordData in LIST.items:
		var name_part: String = (load("res://data/heroes/%s.tres" % record.owner) as HeroData).display_name.get_slice(" ", 0)
		for hero: StringName in record.lives:
			for phase: EnemyPhaseData in record.enemy_for(hero).phases:
				assert_false(name_part.to_lower() in phase.announcement.to_lower(), phase.announcement)
