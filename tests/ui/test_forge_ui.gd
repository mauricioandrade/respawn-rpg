extends GutTest
## A tela da forja: o que cada cartão oferece, o antes e o depois, e se tudo cabe.

const HEROES: Array[String] = ["binga", "dodo", "daniel", "gustavo", "serginho", "rael", "mauricio", "anderson", "pedro"]
const WITH_ART: Array[String] = ["binga", "dodo", "daniel"]

var _screen: ForgeUI
var _talk: SmithTalk = load("res://data/forge/teo_forja.tres")
var _speaker: SpeakerData = load("res://data/speakers/teo.tres")
var _forge: WeaponForge


func before_each() -> void:
	_begin("binga")


func after_each() -> void:
	GameState.reset()


func _begin(id: String) -> void:
	GameState.begin(load("res://data/heroes/%s.tres" % id), load("res://data/modes/aventura.tres"))
	_forge = GameState.progress.forge
	if _screen != null and is_instance_valid(_screen):
		_screen.free()
	_screen = (load("res://scenes/ui/forge_ui.tscn") as PackedScene).instantiate()
	add_child_autofree(_screen)


func _win_everything() -> void:
	for material: MaterialData in GameState.CONFIG.forge.materials:
		for id: StringName in material.sources:
			GameState.progress.clear(id)


func _open(can_rework: bool = true) -> void:
	_screen.open(_talk, _speaker, "Oi.", can_rework)


func _titles() -> Array:
	return _screen._actions.map(func(action: ForgeUI.Action) -> String: return action.title)


func _press(action: StringName) -> void:
	var event := InputEventAction.new()
	event.action = action
	event.pressed = true
	_screen._unhandled_input(event)


func test_without_material_he_refuses() -> void:
	_open()
	_press(&"ui_accept")
	assert_null(_forge.path)
	assert_eq(_screen._speech.text, _talk.no_material)
	assert_true(_screen.visible)


func test_three_forges_temper_and_switch() -> void:
	_win_everything()
	_open()
	_press(&"move_right")
	for level: int in range(1, 4):
		var promised: WeaponData = _screen._actions[0].weapon
		_press(&"ui_accept")
		assert_eq(_forge.level, level)
		assert_same(_forge.weapon(), promised, "o depois virou o hoje")
		assert_eq(_screen._speech.text, _talk.forged[level - 1])
	assert_eq(_titles(), ["Temperar", "Sair"])
	_press(&"ui_accept")
	assert_true(_forge.is_tempered)
	assert_eq(_titles(), ["Sair"])
	_press(&"move_left")
	assert_eq(_titles(), ["Trocar de caminho", "Sair"])
	_press(&"ui_accept")
	assert_eq(_forge.path, _forge.paths()[0])
	assert_false(_forge.is_tempered)
	assert_eq(_forge.level, 3)
	_press(&"ui_cancel")
	assert_false(_screen.visible)


func test_away_from_the_castle_it_only_forges() -> void:
	_win_everything()
	_forge.forge(_forge.paths()[0])
	_open(false)
	_press(&"move_down")
	_press(&"ui_accept")
	assert_false(_forge.is_tempered)
	assert_eq(_screen._speech.text, _talk.only_castle)
	_press(&"move_right")
	_press(&"ui_accept")
	assert_eq(_forge.path, _forge.paths()[0])


## Todo herói, caminho, nível e têmpera: os textos não encostam nos botões nem saem da tela.
func test_everything_fits() -> void:
	for id: String in HEROES:
		for can_rework: bool in [false, true]:
			for start: int in 3:
				for level: int in 4:
					_begin(id)
					_win_everything()
					for i: int in level:
						_forge.forge(_forge.paths()[start])
					_open(can_rework)
					for is_tempered: bool in [false, true]:
						if is_tempered:
							_forge.temper()
						for card: int in 3:
							_screen._choose(card)
							_check_fit("%s %d %d %d" % [id, start, level, card])
					_screen._close()


func _check_fit(text: String) -> void:
	for i: int in _screen._actions.size():
		_screen._select(i)
		var top: float = _screen._action_list.position.y + _screen._titles[0].position.y
		for side: ForgeSide in [_screen._before, _screen._after]:
			if side.visible and side.position.y + side.text_bottom() > top + 3.0:
				fail_test("%s: o texto encosta nos botões" % text)
		if _screen._titles[i].get_minimum_size().x + _screen._costs[i].get_minimum_size().x > _screen._action_list.size.x:
			fail_test("%s: o preço não cabe" % text)
		if _screen._weapon_title.get_minimum_size().x > 346.0:
			fail_test("%s: o nome não cabe" % text)
	for card: ForgeCard in _screen._cards:
		if card._note.get_minimum_size().x > ForgeCard.SIZE.x - 4.0:
			fail_test("%s: %s não cabe no cartão" % [text, card._note.text])
	pass_test(text)


func test_every_line_fits_the_speech_box() -> void:
	_open()
	var lines: Array[String] = _talk.forged + ([_talk.tempered, _talk.switched, _talk.no_material, _talk.only_castle] as Array[String])
	for line: String in lines:
		_screen._speech.text = line
		assert_between(_screen._speech.get_line_count(), 1, 3, line)


func test_art_is_there_for_the_first_three_and_an_emblem_for_the_rest() -> void:
	for id: String in HEROES:
		var hero: HeroData = load("res://data/heroes/%s.tres" % id)
		assert_ne(hero.plain_weapon, "", id)
		for path: WeaponPathData in hero.battle.weapon_paths:
			assert_not_null(path.style.emblem, path.id)
			assert_eq(path.icon != null, id in WITH_ART, path.id)
			for sheets: Array in [
				[hero.sheet_for(false, path), hero.walk_sheet, path.walk_sheet],
				[hero.battle_sheet_for(path), hero.battle_sheet, path.battle_sheet],
			]:
				assert_same(sheets[0], sheets[2] if id in WITH_ART else sheets[1], path.id)
				assert_eq((sheets[0] as Texture2D).get_size(), (sheets[1] as Texture2D).get_size(), path.id)
			assert_same(hero.sheet_for(true, path), hero.earth_sheet, "na Terra não há forja")
	for material: MaterialData in GameState.CONFIG.forge.materials:
		assert_not_null(material.icon, material.id)
		assert_between(material.short_name.length(), 1, 9, material.id)
