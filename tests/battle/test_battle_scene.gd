extends GutTest
## Joga lutas inteiras pela tela, com a animação acelerada.

const FAST: float = 25.0
const TIMEOUT: int = 6000
const HEROES: Array[StringName] = [&"dodo", &"binga", &"daniel", &"gustavo", &"serginho", &"rael", &"mauricio", &"anderson", &"pedro"]

var _left: Array = []


func before_each() -> void:
	Engine.time_scale = FAST
	_left = []


func after_each() -> void:
	Engine.time_scale = 1.0
	GameState.reset()


func _open(hero: StringName, enemies: Array[EnemyData], mode: String = "aventura") -> BattleScene:
	GameState.begin(load("res://data/heroes/%s.tres" % hero), load("res://data/modes/%s.tres" % mode))
	GameState.battle = BattleRequest.new(enemies, "res://scenes/world/room_1a.tscn", Vector3.ZERO)
	var scene: BattleScene = (load("res://scenes/battle/battle.tscn") as PackedScene).instantiate()
	scene.teaches = false
	scene.leave = func(outcome: Battle.Outcome) -> void: _left = [outcome]
	scene.leave_defeated = func() -> void: _left = [Battle.Outcome.DEFEAT]
	add_child_autofree(scene)
	return scene


## Com uma habilidade a mais, que ele ainda não teria.
func _open_with(hero: StringName, enemies: Array[EnemyData], skill: String) -> BattleScene:
	var scene := _open(hero, enemies)
	scene.battle.hero.data = scene.battle.hero.data.duplicate()
	scene.battle.hero.data.skills = scene.battle.hero.data.skills.duplicate()
	scene.battle.hero.data.skills.append(load("res://data/skills/%s.tres" % skill))
	await _menu((scene.get_node("BattleUI") as BattleUI).menu)
	return scene


func _enemy(id: String, life: float = 0.0) -> EnemyData:
	var enemy: EnemyData = (load("res://data/enemies/%s.tres" % id) as EnemyData).duplicate()
	if life > 0.0:
		enemy.life = life
	return enemy


func _press(node: Node, action: StringName) -> void:
	var event := InputEventAction.new()
	event.action = action
	event.pressed = true
	node.call("_unhandled_input", event)


## Escolhe sempre a opção pedida do menu e confirma as telas de fim.
func _play(scene: BattleScene, option: int) -> void:
	var interface: BattleUI = scene.get_node("BattleUI")
	for i: int in TIMEOUT:
		await get_tree().process_frame
		if not _left.is_empty():
			return
		if (interface.get_node("Screen/Ending") as Control).visible:
			_press(interface, &"ui_accept")
		elif scene._dialogue.is_playing:
			_press(scene._dialogue, &"ui_accept")
		elif interface.menu.visible:
			for step: int in option:
				_press(interface.menu, &"move_down")
			_press(interface.menu, &"ui_accept")
			# Com mais de um inimigo, a segunda confirmação escolhe o alvo.
			if interface.menu.visible:
				_press(interface.menu, &"ui_accept")


func test_the_forged_deck_shows_the_cards_ahead() -> void:
	for level: int in 4:
		var hero: HeroData = (load("res://data/heroes/pedro.tres") as HeroData).duplicate()
		hero.battle = hero.battle.duplicate()
		hero.battle.weapon = hero.battle.weapon_paths[2].at(level, false)
		var rng := RandomNumberGenerator.new()
		rng.seed = 3
		var battle := Battle.new(hero.battle, {}, [_enemy("gosma_de_musgo")] as Array[EnemyData], load("res://data/modes/aventura.tres"), load("res://data/combat_config.tres"), rng)
		var status := BattleStatus.new()
		add_child_autofree(status)
		status.setup(battle.hero, hero.accent)
		status.show_hand(battle.hero.hand)
		assert_eq(status._coming.size(), 1 + level)
		assert_eq(status._coming[0], battle.hero.hand.next())
		assert_gt(status._coming_x() - 4.0 - 24.0, BattleStatus.BAR_X + battle.hero.hand.cards.size() * 11.0, "não encosta na mão")


## O que a luta deixa aparece no fim, com o quadro maior e a arma forjada na mão dele.
func test_the_victory_shows_the_material_and_the_forged_weapon() -> void:
	var scene := _open(&"dodo", [_enemy("gosma_de_musgo", 1.0)])
	scene.queue_free()
	for id: StringName in GameState.CONFIG.forge.steps[0].material.sources:
		GameState.progress.clear(id)
	GameState.progress.forge.forge(GameState.progress.forge.paths()[0])
	GameState.battle.encounter_id = &"1b_gosma"
	scene = (load("res://scenes/battle/battle.tscn") as PackedScene).instantiate()
	scene.teaches = false
	scene.leave = func(outcome: Battle.Outcome) -> void: _left = [outcome]
	add_child_autofree(scene)
	var interface: BattleUI = scene.get_node("BattleUI")
	assert_same(scene._hero_unit._sprite.texture, GameState.progress.forge.path.battle_sheet)
	assert_eq(scene._dropped_text(), "\n+1 Couro Bruto")
	interface.show_ending("VITÓRIA!", "a\nb\nc")
	var height: float = interface._ending.size.y
	interface.show_ending("VITÓRIA!", "a\nb\nc" + scene._dropped_text())
	assert_eq(interface._ending.size.y, height + BattleUI.ENDING_LINE_HEIGHT)
	assert_lte(interface._ending_text.position.y + interface._ending_text.get_minimum_size().y, interface._ending_hint.position.y)


func test_each_hero_wins_by_attacking(hero: StringName = use_parameters(HEROES)) -> void:
	var scene := _open(hero, [_enemy("corvo_ladrao", 20.0), _enemy("gosma_de_musgo", 20.0)])
	await _play(scene, 0)
	assert_eq(_left, [Battle.Outcome.VICTORY])
	assert_eq(GameState.progress.level, 2, "a luta rendeu um nível")
	assert_eq(GameState.progress.coins, 10)


func test_flee_leaves_the_battle() -> void:
	await _play(_open(&"binga", [_enemy("gosma_de_musgo")]), 4)
	assert_eq(_left, [Battle.Outcome.FLED])


func test_defeat_goes_back_to_last_save() -> void:
	var enemy := _enemy("lobo_cinzento", 9999.0)
	enemy.attack = 9999.0
	await _play(_open(&"binga", [enemy]), 0)
	assert_eq(_left, [Battle.Outcome.DEFEAT])


func test_the_fight_is_heard_from_the_menu_to_the_ending() -> void:
	watch_signals(AudioBus)
	var scene := _open(&"dodo", [_enemy("gosma_de_musgo", 1.0)])
	assert_eq(AudioBus.music, BattleScene.MUSIC)
	await _play(scene, 0)
	assert_null(AudioBus.music, "a vitória cala a música")
	for sound: AudioStream in [
		MenuSounds.CONFIRM, scene.battle.hero.data.basic_attack.effect.steps[0].sound,
		BattleScene.HIT_SOUND, BattleScene.VICTORY_SOUND,
	]:
		assert_true(_heard().has(sound), sound.resource_path if sound != null else "golpe sem som")


func test_a_forbidden_option_only_beeps() -> void:
	watch_signals(AudioBus)
	var scene := _open(&"dodo", [_enemy("javali_de_musgo")])
	var menu: BattleMenu = (scene.get_node("BattleUI") as BattleUI).menu
	while not menu.visible:
		await get_tree().process_frame
	_press(menu, &"move_up")
	_press(menu, &"ui_accept")
	assert_eq(_heard().slice(-2), [MenuSounds.MOVE, MenuSounds.DENIED])


func _heard() -> Array:
	return range(get_signal_emit_count(AudioBus, "played")).map(
		func(i: int) -> AudioStream: return get_signal_parameters(AudioBus, "played", i)[0]
	)


func test_cannot_flee_from_the_boar() -> void:
	var scene := _open(&"dodo", [_enemy("javali_de_musgo")])
	var menu: BattleMenu = (scene.get_node("BattleUI") as BattleUI).menu
	while not menu.visible:
		await get_tree().process_frame
	for step: int in 4:
		_press(menu, &"move_down")
	_press(menu, &"ui_accept")
	assert_true(menu.visible, "a opção não faz nada")
	assert_eq(scene.battle.turn, 1)


func test_shown_life_matches_the_rules() -> void:
	var scene := _open(&"daniel", [_enemy("lobo_cinzento")])
	var interface: BattleUI = scene.get_node("BattleUI")
	for action: int in 4:
		while not interface.menu.visible:
			await get_tree().process_frame
		_press(interface.menu, &"ui_accept")
	while not interface.menu.visible:
		await get_tree().process_frame
	assert_almost_eq(interface.status._values[0].x, scene.battle.hero.life, 0.01)
	assert_eq(interface.status._values[2].x, float(scene.battle.hero.gauge))


## Cada habilidade, inclusive as que ele só aprende depois, toca até o fim e devolve o menu.
func test_every_skill_plays_to_the_end(hero: StringName = use_parameters(HEROES)) -> void:
	var data: HeroData = (load("res://data/heroes/%s.tres" % hero) as HeroData).duplicate()
	data.battle = data.battle.duplicate()
	data.battle.skills = data.battle.skills + data.battle.later_skills
	for fusion: FusionData in data.battle.fusions:
		data.battle.skills.append(fusion.result)
	var scene := _open(hero, [_enemy("lobo_cinzento", 9999.0), _enemy("gosma_de_musgo", 9999.0)])
	scene.battle.hero.data = data.battle
	var menu: BattleMenu = (scene.get_node("BattleUI") as BattleUI).menu
	var playable: Array[SkillData] = [data.battle.basic_attack]
	for skill: SkillData in data.battle.skills:
		playable.append_array(skill.variants if not skill.variants.is_empty() else [skill] as Array[SkillData])
	for skill: SkillData in playable:
		while not menu.visible:
			await get_tree().process_frame
		scene.battle.enemies[0].marks = maxi(scene.battle.enemies[0].marks, skill.marks_needed)
		if data.battle.lab != null:
			scene.battle.hero.inks.fill(data.battle.lab.maximum)
		scene.battle.hero.summons.resize(mini(scene.battle.hero.summons.size(), 1))
		# São muitos turnos seguidos: sem isto ele cairia no meio da lista.
		scene.battle.hero.life = scene.battle.hero.max_life
		scene.battle.hero.credit = null
		scene.battle.hero.charge = null
		if skill.summon_strength > 0.0 and skill.summon == null and scene.battle.hero.summons.is_empty():
			scene.battle.hero.summons.append(ActiveSummon.new((load("res://data/skills/invocar.tres") as SkillData).summon))
		# Estas gastam o que outra deixou antes: a dose bebida ou o espírito em campo.
		var before: int = -1
		if skill.flushes_drinks():
			before = playable.find_custom(func(other: SkillData) -> bool: return other.drink != null)
		elif skill.takes_summon and scene.battle.hero.summons.is_empty():
			before = playable.find_custom(func(other: SkillData) -> bool: return other.summon != null)
		if before >= 0:
			scene.battle.hero.magic = data.battle.magic
			menu._choose(BattleAction.use_skill(playable[before]))
			while not menu.visible:
				await get_tree().process_frame
		if skill.required_status != &"":
			scene.battle.enemies[0].statuses.append(skill.required_status)
		if data.battle.deck != null:
			var needs_sleeve: bool = skill.card_use == SkillData.CardUse.PLAY_WITH_SLEEVE
			scene.battle.hero.hand.sleeve = data.battle.deck.cards[0] if needs_sleeve else null
			if skill.gathered_card != null and not scene.battle.hero.hand.can_gather(skill.gathered_card):
				continue
			if skill.next_card != null and not scene.battle.hero.hand.can_mark(skill.next_card):
				continue
		if data.battle.gauge != null:
			scene.battle.hero.gauge = skill.gauge_cost
		scene.battle.hero.magic = data.battle.magic
		# Quem acabou de perder a vez recusaria a próxima habilidade que cancela.
		scene.battle.enemies[0].advance_intent()
		scene.battle.enemies[0].blocked = SkillData.IntentEffect.NONE
		menu._choose(BattleAction.use_skill(skill))
		assert_false(menu.visible, skill.display_name)
	while not menu.visible:
		await get_tree().process_frame
	var stage: Node = scene.get_node("Stage")
	assert_eq(stage.process_mode, Node.PROCESS_MODE_INHERIT, "o palco não fica congelado")
	for i: int in scene.battle.enemies.size():
		assert_almost_eq(scene._enemy_life[i], scene.battle.enemies[i].life, 0.01)


func test_every_effect_is_complete() -> void:
	for file: String in ResourceLoader.list_directory("res://data/effects"):
		var effect: EffectData = load("res://data/effects/%s" % file)
		assert_gt(effect.steps.size(), 0, file)
		assert_lte(effect.release_time, effect.hit_time, file)
		assert_true(effect.steps.any(func(step: EffectStep) -> bool: return step.sound != null), "sem som: " + file)
		for step: EffectStep in effect.steps:
			if step.sheet != null:
				assert_eq(step.sheet.get_width() % step.frames, 0, file)
				assert_lt(step.frame_at(step.length() - 0.001), step.frames, file)


func test_every_skill_and_enemy_is_ready_for_the_screen() -> void:
	for folder: String in ["skills", "enemies"]:
		for file: String in ResourceLoader.list_directory("res://data/%s" % folder):
			# Etapas e golpes do Rei: quem os usa é conferido abaixo.
			if file.ends_with("/"):
				continue
			var resource: Resource = load("res://data/%s/%s" % [folder, file])
			if resource is SkillData:
				assert_ne((resource as SkillData).display_name, "", file)
				assert_ne((resource as SkillData).description, "", file)
				assert_not_null((resource as SkillData).effect, file)
				var statuses: Array[StringName] = [(resource as SkillData).applied_status, (resource as SkillData).hero_status]
				if (resource as SkillData).barrier != null:
					statuses.append((resource as SkillData).barrier.status)
				if (resource as SkillData).curse != null:
					statuses.append((resource as SkillData).curse.status)
				if (resource as SkillData).drink != null:
					statuses.append((resource as SkillData).drink.status)
				for status: StringName in statuses:
					assert_true(status == &"" or ResourceLoader.exists(BattleScene.STATUS_PATH % status), file)
			else:
				assert_not_null((resource as EnemyData).battle_sheet, file)
				# Quem tem etapas guarda os golpes nelas.
				var lists: Array = (resource as EnemyData).phases.map(
					func(phase: EnemyPhaseData) -> Array[EnemyMoveData]: return phase.moves
				)
				if lists.is_empty():
					lists = [(resource as EnemyData).moves]
				for moves: Array[EnemyMoveData] in lists:
					assert_gt(moves.size(), 0, file)
					for move: EnemyMoveData in moves:
						assert_not_null(move.effect, "%s / %s" % [file, move.display_name])
						if move.ailment != null:
							assert_true(ResourceLoader.exists(BattleScene.STATUS_PATH % move.ailment.status), file)


func test_every_skill_fits_the_battle_panel(hero: StringName = use_parameters(HEROES)) -> void:
	var scene := _open(hero, [_enemy("lobo_cinzento")])
	var data: HeroBattleData = scene.battle.hero.data
	var interface: BattleUI = scene.get_node("BattleUI")
	var description: Label = interface.get_node("Screen/Description")
	var known: Array[SkillData] = data.skills + data.later_skills
	for fusion: FusionData in data.fusions:
		known.append(fusion.result)
	for skill: SkillData in known.duplicate():
		known.append_array(skill.variants)
	if data.deck != null:
		for card: CardData in data.deck.cards:
			known.append(card.skill)
	for skill: SkillData in known:
		description.text = SkillText.describe(skill, data)
		assert_lte(description.get_line_count(), 5, skill.display_name)
		var width: float = description.get_theme_font("font").get_string_size(
			"> " + skill.display_name, HORIZONTAL_ALIGNMENT_LEFT, -1, description.get_theme_font_size("font_size")
		).x
		assert_lte(width, interface.menu.size.x, skill.display_name)


func test_target_list_tells_the_whole_name() -> void:
	var scene := _open(&"dodo", [_enemy("lobo_cinzento"), _enemy("repetente")])
	var interface: BattleUI = scene.get_node("BattleUI")
	interface.menu._pick_target(scene.battle.hero.data.skills[0], 0, true)
	assert_string_contains(interface.menu._options[1].description, scene.battle.enemies[1].data.display_name)
	var description: Label = interface.get_node("Screen/Description")
	for file: String in ResourceLoader.list_directory("res://data/enemies"):
		if not file.ends_with("/"):
			var enemy: EnemyData = load("res://data/enemies/" + file)
			description.text = BattleMenu.TARGET_TEXT % [enemy.display_name, "Atrás do escudo: recebe só 50% do golpe."]
			assert_lte(description.get_line_count(), 5, enemy.display_name)


func test_life_carries_over_to_the_next_battle() -> void:
	var scene := _open(&"binga", [_enemy("gosma_de_musgo")])
	scene.free()
	GameState.progress.life = 30.0
	GameState.progress.magic = 10
	scene = (load("res://scenes/battle/battle.tscn") as PackedScene).instantiate()
	scene.teaches = false
	add_child_autofree(scene)
	assert_eq(scene.battle.hero.life, 30.0)
	assert_eq(scene.battle.hero.magic, 10)


func test_every_item_and_the_candle_play_to_the_end() -> void:
	var scene: BattleScene = await _open(&"binga", [_enemy("lobo_cinzento", 5000.0), _enemy("lobo_cinzento", 5000.0)])
	var battle: Battle = scene.battle
	var candle: GearData = load("res://data/gear/vela_reserva.tres")
	battle.hero.gear = [candle] as Array[GearData]
	var tonic := AilmentData.new()
	tonic.status = &"tonto"
	tonic.turns = 9
	for item: ItemData in GameState.CONFIG.items:
		await _menu(scene._ui.menu)
		battle.items[item] = 1
		battle.hero.magic = 0
		battle.hero.add_ailment(tonic)
		var action := BattleAction.use_item(item, 1 if item.needs_target() else 0)
		assert_true(battle.is_valid(action), item.id)
		scene._ui.menu._choose(action)
		await _menu(scene._ui.menu)
		assert_eq(battle.items[item], 0, item.id)
	battle.hero.life = 1.0
	for i: int in 4:
		if battle.spent_gear == null:
			await _menu(scene._ui.menu)
			battle.hero.life = 1.0
			scene._ui.menu._choose(BattleAction.use_skill(battle.hero.data.basic_attack))
	await _menu(scene._ui.menu)
	assert_eq(battle.spent_gear, candle)
	assert_true(battle.hero.is_alive())


## A conversa para a luta, toca uma vez e não volta na revanche.
func test_boss_talks_with_every_hero_only_once(hero: StringName = use_parameters(HEROES)) -> void:
	for id: String in ["javali_de_musgo", "diretora_espectral", "verme_da_refinaria", "rival_%s" % hero, "rei_%s" % hero]:
		var boss := _enemy(id, 9999.0)
		boss.attack = 0.1
		for rematch: bool in [false, true]:
			if not rematch:
				GameState.begin(load("res://data/heroes/%s.tres" % hero), load("res://data/modes/aventura.tres"))
			GameState.battle = BattleRequest.new([boss] as Array[EnemyData], "res://scenes/world/room_1a.tscn", Vector3.ZERO)
			var scene: BattleScene = (load("res://scenes/battle/battle.tscn") as PackedScene).instantiate()
			scene.teaches = false
			add_child(scene)
			var enemy: EnemyData = scene.battle.enemies[0].data
			var line_count: int = 0
			if enemy.talk != null:
				assert_eq(enemy.talk.lines_for(hero).size(), 2, id)
				scene._talk_once(enemy.id, enemy.talk)
				line_count = 2
			else:
				var offer: EnemyMoveData = enemy.phases[2].moves.filter(func(move: EnemyMoveData) -> bool: return move.answer != null)[0]
				assert_eq(offer.answer.lines_for(hero).size(), 1, id)
				scene._talk_once(offer.id, offer.answer)
				line_count = 1
			assert_eq(scene._dialogue.is_playing, not rematch, id)
			for i: int in line_count * 2:
				if scene._dialogue.is_playing:
					var text: Label = scene._dialogue.get_node("Box/Text")
					assert_lte(text.get_line_count(), 3, text.text)
					_press(scene._dialogue, &"ui_accept")
			assert_false(scene._dialogue.is_playing)
			scene.free()


func test_the_fight_waits_for_the_conversation() -> void:
	var boss := _enemy("javali_de_musgo", 5000.0)
	boss.attack = 0.1
	var scene := _open(&"rael", [boss])
	await _menu(scene._ui.menu)
	scene.battle.enemies[0].life = 2000.0
	scene._ui.menu._choose(BattleAction.defend())
	await _menu(scene._ui.menu)
	scene._ui.menu._choose(BattleAction.defend())
	while not scene._dialogue.is_playing:
		await get_tree().process_frame
	await wait_process_frames(5)
	assert_false(scene._ui.menu.visible)
	while scene._dialogue.is_playing:
		_press(scene._dialogue, &"ui_accept")
	await _menu(scene._ui.menu)
	assert_eq(scene.battle.actions_left, 2)


func test_every_short_line_fits_over_the_hero(hero: StringName = use_parameters(HEROES)) -> void:
	var lines: BattleLines = (load("res://data/heroes/%s.tres" % hero) as HeroData).battle_lines
	assert_eq(lines.texts.size(), BattleLines.Moment.size())
	var scene := _open(hero, [_enemy("lobo_cinzento")])
	for text: String in lines.texts.values():
		scene._ui.speak(text, scene._head(BattleEvent.HERO) + BattleScene.BALLOON_LIFT)
		var balloon: SpeechBalloon = scene._ui._balloon
		assert_lte(balloon._label.get_line_count(), 3, text)
		assert_true(Rect2(0, 0, 480, 190).encloses(balloon.get_rect()), "%s %s" % [text, balloon.get_rect()])


func test_defeat_does_not_spend_the_bag() -> void:
	var enemy := _enemy("lobo_cinzento", 9999.0)
	# O primeiro golpe já derruba, depois de duas poções gastas.
	var blow: EnemyMoveData = enemy.moves[0].duplicate()
	blow.power = 9999.0
	enemy.moves = [blow]
	var before: Dictionary = GameState.progress.items.duplicate()
	await _play(_open(&"binga", [enemy]), 2)
	assert_eq(_left, [Battle.Outcome.DEFEAT])
	assert_eq(GameState.progress.items, before)


func _texts(menu: BattleMenu) -> Array:
	return menu._options.map(func(option: BattleMenu.Option) -> String: return option.label)


func test_formula_opens_the_choice_between_drinking_and_throwing() -> void:
	var scene := _open(&"anderson", [_enemy("lobo_cinzento", 9999.0)])
	var interface: BattleUI = scene.get_node("BattleUI")
	while not interface.menu.visible:
		await get_tree().process_frame
	interface.menu._show_skills()
	_press(interface.menu, &"ui_accept")
	assert_eq(_texts(interface.menu), ["Beber", "Arremessar"])
	_press(interface.menu, &"ui_accept")
	assert_false(interface.menu.visible)
	assert_eq(scene._spoken_name(load("res://data/skills/beber_vermelha.tres")), "Fórmula Vermelha")
	while not interface.menu.visible:
		await get_tree().process_frame
	assert_eq(interface.status._inks, scene.battle.hero.inks)
	assert_eq(interface.status._dose_count, scene.battle.hero.drinks.size())


func test_card_menu_shows_the_hand_the_sleeve_and_the_combo() -> void:
	var scene := _open(&"pedro", [_enemy("lobo_cinzento", 9999.0), _enemy("gosma_de_musgo", 9999.0)])
	var interface: BattleUI = scene.get_node("BattleUI")
	var hand: CardHand = scene.battle.hero.hand
	while not interface.menu.visible:
		await get_tree().process_frame
	assert_eq(interface.status._cards, hand.cards)
	hand.sleeve = hand.cards[0]
	_press(interface.menu, &"ui_accept")
	assert_eq(interface.menu._options.size(), 4)
	assert_string_starts_with(_texts(interface.menu)[3], "Manga")
	_press(interface.menu, &"ui_accept")
	assert_eq(interface.menu._options.size(), 2, "escolhe quem recebe a carta")
	interface.menu._show_root()
	var others: Array[CardData] = scene.battle.hero.data.deck.cards.filter(
		func(card: CardData) -> bool: return card != hand.cards[0]
	)
	hand._sequence = others
	_press(interface.menu, &"ui_accept")
	assert_string_contains(interface.menu._options[0].description, "acerta todos")
	_press(interface.menu, &"ui_accept")
	assert_false(interface.menu.visible, "acerta todos: não pergunta em quem")


func test_school_battle_plays_every_trick_until_the_boss_falls() -> void:
	# Pouca vida e muitos golpes: passa pelas três etapas, com cura, ajuda e veneno no caminho.
	for enemies: Array in [
		[_enemy("inspetor_de_osso", 60.0), _enemy("carnical_da_cantina", 60.0)],
		[_enemy("mumia_da_enfermaria", 60.0), _enemy("repetente", 60.0)],
		[_enemy("diretora_espectral", 90.0)],
	]:
		_left.clear()
		var group: Array[EnemyData] = []
		group.assign(enemies)
		var scene := _open(&"dodo", group, "historia")
		scene.battle.hero.life = 9999.0
		await _play(scene, 0)
		assert_eq(_left, [Battle.Outcome.VICTORY], enemies[0].display_name)


func test_spell_shows_its_concentration_until_it_breaks() -> void:
	var scene := _open(&"dodo", [_enemy("inspetor_de_osso", 200.0)])
	var interface: BattleUI = scene.get_node("BattleUI")
	while not interface.menu.visible:
		await get_tree().process_frame
	assert_eq(scene.battle.enemies[0].intent().id, &"sino")
	assert_gt(scene.battle.enemies[0].concentration, 0.0)
	scene.battle.enemies[0].concentration = 1.0
	_press(interface.menu, &"ui_accept")
	if interface.menu.visible:
		_press(interface.menu, &"ui_accept")
	while not interface.menu.visible:
		await get_tree().process_frame
	assert_eq(scene.battle.enemies[0].concentration, 0.0)
	assert_eq(scene.battle.actions_left, 1)


func test_banned_options_are_shown_but_do_not_open() -> void:
	var scene := _open(&"dodo", [_enemy("diretora_espectral")])
	var menu: BattleMenu = (scene.get_node("BattleUI") as BattleUI).menu
	while not menu.visible:
		await get_tree().process_frame
	# Uma etapa por linha: itens, habilidades e Defender.
	var banned: Array[int] = [2, 1, 3]
	for phase: int in 3:
		scene.battle.enemies[0].phase = phase
		menu.open()
		for i: int in range(1, 4):
			assert_eq(menu._options[i].description == BattleMenu.BANNED, i == banned[phase], "etapa %d, opção %d" % [phase, i])
		for step: int in banned[phase]:
			_press(menu, &"move_down")
		_press(menu, &"ui_accept")
		assert_eq(menu._options.size(), 5, "continua no menu principal")
		assert_eq(scene.battle.actions_left, 2)


## O ciclo do Verme na tela: derrama, mergulha, some do alcance, o fogo o traz tonto e o chão volta ao normal.
func test_boss_dives_and_the_fire_brings_it_back() -> void:
	var boss := _enemy("verme_da_refinaria", 9999.0)
	boss.attack = 0.1
	var scene := _open(&"dodo", [boss])
	var menu: BattleMenu = (scene.get_node("BattleUI") as BattleUI).menu
	var tag: Control = scene.get_node("BattleUI/Screen/Floor")
	var sprite: Sprite3D = scene._enemy_units[0]._sprite
	await _menu(menu)
	assert_eq(menu._options.size(), 5)
	assert_false(tag.visible)
	while not scene.battle.enemies[0].is_submerged:
		menu._choose(BattleAction.defend())
		await _menu(menu)
	assert_eq(menu._options.size(), 6, "com óleo aparece Acender óleo")
	assert_false(menu._options[0].is_enabled, "ninguém ao alcance do ataque")
	assert_true(tag.visible)
	assert_false(sprite.visible)
	menu._choose(BattleAction.light())
	await _menu(menu)
	assert_true(sprite.visible)
	assert_almost_eq(sprite.scale, Vector3.ONE, Vector3.ONE * 0.05)
	assert_true(menu._options[0].is_enabled)
	assert_eq(menu._options.size(), 5)
	while scene.battle.ground.is_burning():
		menu._choose(BattleAction.defend())
		await _menu(menu)
	assert_eq(tag.visible, scene.battle.ground.has_oil())


func _menu(menu: BattleMenu) -> void:
	while not menu.visible:
		await get_tree().process_frame


## Escudo, tranca, sopro e espelho da torre: as marcas aparecem, somem e o menu avisa.
func test_guard_shields_the_others_until_it_falls() -> void:
	var guard := _enemy("guarda_da_cripta", 1.0)
	var scene := _open(&"dodo", [_enemy("alma_na_fila", 900.0), guard])
	var menu: BattleMenu = (scene.get_node("BattleUI") as BattleUI).menu
	await _menu(menu)
	assert_true(scene.battle.is_covered(0))
	assert_true(scene._enemy_units[0].has_status(BattleScene.COVERED_STATUS))
	var attack: SkillData = scene.battle.hero.data.basic_attack
	assert_string_contains(menu._target_text(attack, 0), "50%")
	menu._choose(BattleAction.use_skill(attack, 1))
	await _menu(menu)
	assert_false(scene.battle.is_covered(0))
	assert_false(scene._enemy_units[0].has_status(BattleScene.COVERED_STATUS))


func test_clerk_locks_a_skill_and_the_menu_says_so() -> void:
	var clerk := _enemy("escrivao_de_chifre", 9999.0)
	clerk.attack = 0.1
	var scene := _open(&"binga", [clerk])
	var menu: BattleMenu = (scene.get_node("BattleUI") as BattleUI).menu
	await _menu(menu)
	var skill: SkillData = scene.battle.hero.data.skills[0]
	for turn: int in 6:
		if scene.battle.hero.locked_skill != null:
			break
		scene.battle.hero.magic = 99
		menu._choose(BattleAction.use_skill(skill, 0))
		await _menu(menu)
	assert_eq(scene.battle.hero.locked_skill, skill)
	assert_true(scene._hero_unit.has_status(BattleScene.LOCKED_STATUS))
	menu._show_skills()
	assert_true(menu._options.any(func(option: BattleMenu.Option) -> bool: return option.description.begins_with("Indeferida!")))
	menu.open()
	while scene.battle.hero.locked_skill != null:
		menu._choose(BattleAction.defend())
		await _menu(menu)
	assert_false(scene._hero_unit.has_status(BattleScene.LOCKED_STATUS))


func test_every_rival_fight_plays_to_the_end(hero: StringName = use_parameters(HEROES)) -> void:
	var scene := _open(hero, [_enemy("rival_%s" % hero, 220.0)], "historia")
	scene.battle.hero.life = 9999.0
	_left.clear()
	await _play(scene, 0)
	assert_eq(_left, [Battle.Outcome.VICTORY])


func test_menu_explains_why_the_tower_skills_wait() -> void:
	var daniel : BattleScene = await _open_with(&"daniel", [_enemy("lobo_cinzento")], "incorporar")
	assert_string_contains(_description_of(daniel, "Incorporar"), "Chame um espírito")
	var anderson : BattleScene = await _open_with(&"anderson", [_enemy("lobo_cinzento")], "limpar_cabecote")
	assert_string_contains(_description_of(anderson, "Limpar Cabeçote"), "beba uma fórmula")
	var binga : BattleScene = await _open_with(&"binga", [_enemy("lobo_cinzento", 999.0)], "bituca_acesa")
	assert_string_contains(_description_of(binga, "Bituca Acesa"), "Explode")
	binga.battle.enemies[0].add_curse((load("res://data/skills/bituca_acesa.tres") as SkillData).curse)
	assert_string_contains(_description_of(binga, "Bituca Acesa"), "Já está no alvo")


func test_superset_tells_the_second_card_and_always_asks_for_a_target() -> void:
	var scene : BattleScene = await _open_with(&"pedro", [_enemy("lobo_cinzento", 999.0), _enemy("lobo_cinzento", 999.0)], "superset")
	var menu: BattleMenu = (scene.get_node("BattleUI") as BattleUI).menu
	var hand: CardHand = scene.battle.hero.hand
	menu._show_cards(load("res://data/skills/superset.tres"))
	assert_eq(menu._options.size(), 3)
	assert_string_contains(menu._options[0].description, "Depois sai a %s" % hand.next().display_name)
	menu._options[0].choose.call()
	assert_eq(menu._options.size(), 2, "escolhe quem recebe as cartas")


func _description_of(scene: BattleScene, skill: String) -> String:
	var menu: BattleMenu = (scene.get_node("BattleUI") as BattleUI).menu
	menu._show_skills()
	return menu._options[menu._options.find_custom(func(option: BattleMenu.Option) -> bool: return option.label == skill)].description


func test_long_sheets_have_their_own_defeat() -> void:
	var boar: EnemyData = load("res://data/enemies/javali_de_musgo.tres")
	var frames := FrameSet.of_enemy(boar.battle_sheet)
	assert_eq(frames.count, 12)
	assert_eq(boar.battle_sheet.get_width() % frames.count, 0)
	var unit := BattleUnit.new()
	add_child_autofree(unit)
	unit.setup(boar.battle_sheet, true)
	var sprite: Sprite3D = unit.get_child(0)
	await unit.fall(true)
	assert_eq(sprite.frame, frames.defeat.back(), "termina no chão")
	assert_eq(sprite.rotation.z, 0.0, "a queda é desenhada, não girada")
	assert_false(unit.visible)


func test_attack_frames_share_the_time() -> void:
	var boar: EnemyData = load("res://data/enemies/javali_de_musgo.tres")
	var unit := BattleUnit.new()
	add_child_autofree(unit)
	unit.setup(boar.battle_sheet, true)
	unit.set_process(false)
	var sprite: Sprite3D = unit.get_child(0)
	unit._play(FrameSet.of_enemy(boar.battle_sheet).windup, 0.4)
	unit._process(0.1)
	assert_eq(sprite.frame, 4)
	unit._process(0.15)
	assert_eq(sprite.frame, 5)
	unit._process(1.0)
	assert_eq(sprite.frame, 5, "espera o golpe no último quadro")
	# Inimigo não canaliza como herói: usa o preparo do ataque.
	unit.cast(0.4)
	unit._process(0.1)
	assert_eq(sprite.frame, 4)


func test_every_enemy_sheet_matches_its_frame_set() -> void:
	for file: String in ResourceLoader.list_directory("res://data/enemies"):
		if file.ends_with("/"):
			continue
		var enemy: EnemyData = load("res://data/enemies/%s" % file)
		var sheets: Array = enemy.phases.map(func(phase: EnemyPhaseData) -> Texture2D: return phase.sheet)
		sheets.append_array([enemy.battle_sheet, enemy.broken_sheet])
		for sheet: Texture2D in sheets.filter(func(it: Texture2D) -> bool: return it != null):
			var count: int = FrameSet.of_enemy(sheet).count
			var frame_width: float = float(sheet.get_width()) / count
			# As criaturas largas só existem na folha longa.
			var widest: float = 2.0 if count == 12 else 1.6
			assert_between(frame_width / sheet.get_height(), 1.2, widest, file)


## Só o gigante, que luta sozinho, leva a placa para o lado. Em grupo elas ficariam uma sobre a outra.
func test_only_lone_giants_move_their_plate_to_the_side() -> void:
	for id: String in ["repetente", "inspetor_de_osso", "mumia_da_enfermaria", "carnical_da_cantina"]:
		assert_false(BattleScene._is_giant(_bulk(id), 1), id)
	for id: String in ["diretora_espectral", "minotauro_perdido", "fornalheiro", "verme_da_refinaria", "boi_de_carga"]:
		assert_true(BattleScene._is_giant(_bulk(id), 1), id)
		assert_false(BattleScene._is_giant(_bulk(id), 2), id)


func _bulk(id: String) -> float:
	var unit := BattleUnit.new()
	add_child_autofree(unit)
	unit.setup(_enemy(id).battle_sheet, true)
	return unit.bulk


func test_plate_goes_beside_whoever_is_taller_than_it() -> void:
	for width: float in [0.0, 98.0, 254.0]:
		var place: Vector2 = BattleUI.beside(180.0, width)
		assert_gt(place.x + 60.0 - width * 0.5, 180.0, "não cobre o inimigo")
		assert_lt(place.x + 60.0 + width * 0.5, 480.0, "não sai da tela")
	var interface: BattleUI = (load("res://scenes/battle/battle.tscn") as PackedScene).instantiate().find_children("*", "BattleUI")[0]
	autofree(interface.owner if interface.owner != null else interface)
	var floor_box: Control = interface.get_node("Screen/Floor")
	assert_gt(BattleUI.PLATE_BESIDE_TOP - 2.0, floor_box.offset_bottom, "não encosta no aviso do chão")


func test_bar_beside_a_giant_starts_right_next_to_it() -> void:
	var side: float = 192.0
	var place: Vector2 = BattleUI.beside(side, 102.0)
	assert_almost_eq(place.x + 60.0 - BattleUI.PLATE_ROOM * 0.5, side + BattleUI.PLATE_GAP, 1.0, "encostada no inimigo")


func test_long_move_names_spread_instead_of_overlapping() -> void:
	var other := Vector2(180, 60)
	assert_eq(BattleUI.clear_of(Vector2(100, 58), 98.0, other, 98.0), Vector2(180.0 - 98.0 - BattleUI.PLATE_GAP, 58), "nomes compridos: abre")
	assert_eq(BattleUI.clear_of(Vector2(100, 58), 70.0, other, 70.0), Vector2(100, 58), "nomes curtos: fica")
	assert_eq(BattleUI.clear_of(Vector2(170, 20), 98.0, other, 98.0), Vector2(170, 20), "já está bem acima: fica")
	assert_eq(BattleUI.clear_of(Vector2(170, 58), 0.0, other, 98.0), Vector2(170, 58), "sem texto: fica")


func test_long_names_stay_inside_the_screen() -> void:
	var place: Vector2 = BattleUI.inside_screen(Vector2(-20, -9), 198.0)
	assert_eq(place, Vector2(99.0 - 60.0 + BattleUI.PLATE_SIDE, BattleUI.PLATE_SIDE))
	assert_eq(BattleUI.inside_screen(Vector2(120, 0), 98.0, 13.0).y, BattleUI.PLATE_SIDE + 13.0, "as marcas cabem em cima")
	assert_eq(BattleUI.inside_screen(Vector2(120, 50), 98.0), Vector2(120, 50), "já cabe: fica")


## Sozinho, o nome inteiro. Em grupo, o curto, igual ao do menu.
func test_plate_tells_who_the_enemy_is() -> void:
	var alone := _open(&"dodo", [_enemy("pedregulho_aposentado")])
	assert_eq(alone._ui.plate(0)._name.text, "Sentinela Esquecida")
	alone._ui.plate(0).clear_intent()
	assert_eq(alone._ui.plate(0)._name.text, "Sentinela Esquecida", "o golpe some, o nome fica")
	var pair := _open(&"dodo", [_enemy("repetente"), _enemy("lobo_cinzento")])
	assert_eq(pair._ui.plate(0)._name.text, "Condenado")
	assert_eq(pair._ui.plate(1)._name.text, "Lobo")


func test_every_enemy_has_a_voice() -> void:
	for file: String in ResourceLoader.list_directory("res://data/enemies"):
		if not file.ends_with(".tres"):
			continue
		var enemy: EnemyData = load("res://data/enemies/" + file)
		assert_not_null(enemy.voice, file)
		assert_not_null(enemy.voice.entrance, file)
		assert_not_null(enemy.voice.defeat, file)


## Dois lobos entram com uma voz só, e quem é de outra família vem logo depois.
func test_voices_enter_once_and_fall() -> void:
	var heard: Array[AudioStream] = []
	var listen: Callable = func(sound: AudioStream) -> void: heard.append(sound)
	AudioBus.played.connect(listen)
	var wolf := _enemy("lobo_cinzento", 1.0)
	var scene := _open(&"dodo", [wolf, _enemy("lobo_cinzento", 900.0), _enemy("corvo_ladrao", 900.0)])
	await _menu(scene._ui.menu)
	await wait_seconds(0.5)
	assert_eq(heard.count(wolf.voice.entrance), 1)
	assert_eq(heard.count((load("res://data/voices/ave.tres") as VoiceData).entrance), 1)
	scene._ui.menu._choose(BattleAction.use_skill(scene.battle.hero.data.basic_attack, 0))
	await _menu(scene._ui.menu)
	assert_eq(heard.count(wolf.voice.defeat), 1)
	AudioBus.played.disconnect(listen)


func test_boss_changes_phase_with_its_own_voice() -> void:
	var heard: Array[AudioStream] = []
	var listen: Callable = func(sound: AudioStream) -> void: heard.append(sound)
	AudioBus.played.connect(listen)
	var boss := _enemy("rei_dodo", 5000.0)
	boss.attack = 0.1
	var scene := _open(&"dodo", [boss])
	await _menu(scene._ui.menu)
	assert_same(AudioBus.music, boss.phases[0].music)
	scene.battle.enemies[0].life = boss.life * boss.phases[1].life_ratio - 1.0
	scene._ui.menu._choose(BattleAction.defend())
	await _menu(scene._ui.menu)
	scene._ui.menu._choose(BattleAction.defend())
	await _menu(scene._ui.menu)
	assert_eq(heard.count(boss.voice.rage), 1)
	assert_eq(heard.count(BattleScene.THREAT_SOUND), 0)
	assert_same(AudioBus.music, boss.phases[1].music)
	AudioBus.played.disconnect(listen)


## Abre a luta com um ramo inteiro aceso e tudo aprendido.
func _open_specialist(hero_id: StringName, branch: int, skill: String, enemies: Array[EnemyData]) -> BattleScene:
	GameState.begin(load("res://data/heroes/%s.tres" % hero_id), load("res://data/modes/aventura.tres"))
	var progress: HeroProgress = GameState.progress
	progress.level = 20
	for known: SkillData in progress.known_skills():
		progress.toggle(known)
	progress.learn(load("res://data/skills/%s.tres" % skill))
	for later: SkillData in GameState.hero.battle.later_skills:
		progress.learn(later)
	for fusion: FusionData in GameState.hero.battle.fusions:
		progress.learn(fusion.result)
	for i: int in 4:
		progress.tree.light(progress.tree.branches()[branch])
	progress.recover(1.0)
	GameState.battle = BattleRequest.new(enemies, "res://scenes/world/room_1a.tscn", Vector3.ZERO)
	var scene: BattleScene = (load("res://scenes/battle/battle.tscn") as PackedScene).instantiate()
	scene.teaches = false
	scene.leave = func(outcome: Battle.Outcome) -> void: _left = [outcome]
	scene.leave_defeated = func() -> void: _left = [Battle.Outcome.DEFEAT]
	add_child_autofree(scene)
	await _menu((scene.get_node("BattleUI") as BattleUI).menu)
	return scene


func test_the_flood_leaves_the_target_wet_on_screen() -> void:
	var scene: BattleScene = await _open_specialist(&"binga", 0, "poca", [_enemy("lobo_cinzento", 3000.0)])
	var interface: BattleUI = scene.get_node("BattleUI")
	assert_eq(interface.status._action_color, GameState.progress.tree.branches()[0].color)
	scene.battle.enemies[0].statuses.append(&"encharcado")
	var spark: SkillData = GameState.progress.tree.improved(load("res://data/skills/faisca.tres"))
	scene.battle.hero.data.skills.append(spark)
	interface.menu._choose(BattleAction.use_skill(spark, 0))
	await _menu(interface.menu)
	assert_true(&"encharcado" in scene.battle.enemies[0].statuses)


func test_a_full_guild_fits_the_field() -> void:
	var scene: BattleScene = await _open_specialist(&"daniel", 0, "raid", [_enemy("lobo_cinzento", 3000.0)])
	var interface: BattleUI = scene.get_node("BattleUI")
	var raid: SkillData = scene.battle.hero.data.skills.filter(func(skill: SkillData) -> bool: return skill.id == &"raid")[0]
	interface.menu._choose(BattleAction.use_skill(raid))
	await _menu(interface.menu)
	assert_eq(scene._spirits._spirits.size(), 3)


func test_a_cool_head_keeps_playing() -> void:
	var scene: BattleScene = await _open_specialist(&"daniel", 1, "lag", [_enemy("lobo_cinzento", 3000.0)])
	var interface: BattleUI = scene.get_node("BattleUI")
	scene.battle.hero.gauge = 99
	for i: int in 2:
		interface.menu._choose(BattleAction.use_skill(scene.battle.hero.data.basic_attack, 0))
		await _menu(interface.menu)
	assert_eq(scene.battle.turn, 2)
	assert_eq(scene.battle.actions_left, 1)
	assert_eq(interface.status._actions, 1)


func test_the_collectors_hit_the_enemy_on_screen() -> void:
	var scene: BattleScene = await _open_specialist(&"gustavo", 1, "passa_o_pix", [_enemy("lobo_cinzento", 3000.0)])
	var interface: BattleUI = scene.get_node("BattleUI")
	scene.battle.hero.gauge = 90
	var loan: SkillData = GameState.progress.tree.improved(load("res://data/skills/pega_emprestado.tres"))
	scene.battle.hero.data.skills.append(loan)
	interface.menu._choose(BattleAction.use_skill(loan))
	await _menu(interface.menu)
	assert_lt(scene.battle.enemies[0].life, scene.battle.enemies[0].max_life)
	assert_almost_eq(scene._enemy_life[0], scene.battle.enemies[0].life, 0.01, "a barra na tela acompanha")


func test_hiding_shows_the_surprise_on_the_hero() -> void:
	var scene: BattleScene = await _open_specialist(&"serginho", 2, "pilha_de_refri", [_enemy("lobo_cinzento", 3000.0)])
	var interface: BattleUI = scene.get_node("BattleUI")
	var hide: SkillData = GameState.progress.tree.improved(load("res://data/skills/pega_no_fundo.tres"))
	scene.battle.hero.data.skills.append(hide)
	interface.menu._choose(BattleAction.use_skill(hide))
	await _menu(interface.menu)
	assert_true(scene._hero_unit.has_status(&"saiu_do_nada"))
	interface.menu._choose(BattleAction.use_skill(scene.battle.hero.data.basic_attack, 0))
	await _menu(interface.menu)
	assert_false(scene._hero_unit.has_status(&"saiu_do_nada"))


func test_the_second_wind_plays_on_screen() -> void:
	var scene: BattleScene = await _open_specialist(&"rael", 2, "corte_final", [_enemy("lobo_cinzento", 3000.0)])
	var interface: BattleUI = scene.get_node("BattleUI")
	scene.battle.hero.life = scene.battle.hero.max_life * 0.4
	for i: int in 2:
		interface.menu._choose(BattleAction.defend())
		await _menu(interface.menu)
	assert_true(scene.battle.hero.had_second_wind)
	assert_almost_eq(interface.status._values[2].x, float(scene.battle.hero.gauge), 0.01)


## Barras e tintas maiores cabem no painel.
func test_bigger_bars_fit_the_panel() -> void:
	var scene: BattleScene = await _open_specialist(&"anderson", 2, "coquetel_cmyk", [_enemy("lobo_cinzento", 3000.0)])
	var status: BattleStatus = (scene.get_node("BattleUI") as BattleUI).status
	var each: float = scene.battle.hero.data.lab.maximum * 7.0
	assert_eq(status._inks, [3, 3, 3] as Array[int])
	assert_lte(BattleStatus.BAR_X + 2.0 * (each + 5.0) + each, 168.0)


## Uma lição por turno, cada uma uma vez na campanha.
func test_the_first_fight_teaches_the_basics_then_the_hero_rule() -> void:
	for hero: StringName in HEROES:
		var scene := _open(hero, [_enemy("gosma_de_musgo", 900.0)])
		scene.teaches = true
		var menu: BattleMenu = (scene.get_node("BattleUI") as BattleUI).menu
		for lesson: BattleLesson in BattleScene.LESSONS.lessons:
			var lines: Array[DialogueLine] = lesson.dialogue.lines_for(hero)
			assert_eq(lines.size(), 2, hero)
			while not scene._dialogue.is_playing:
				if menu.visible:
					scene._on_action_chosen(BattleAction.defend())
					menu.hide()
				await get_tree().process_frame
			assert_false(menu.visible, "o menu espera a lição")
			assert_true(GameState.progress.is_cleared(lesson.id))
			var label: Label = scene._dialogue.get_node("Box/Text")
			for line: DialogueLine in lines:
				assert_eq(label.text, line.text_for(hero))
				await get_tree().process_frame
				assert_lte(label.get_line_count() * label.get_line_height(), int(label.size.y), label.text)
				_press(scene._dialogue, &"ui_accept")
				_press(scene._dialogue, &"ui_accept")
			await _menu(menu)
		assert_null(BattleScene.LESSONS.next_for(GameState.progress))
		scene.free()


func test_experienced_heroes_are_not_taught() -> void:
	GameState.begin(load("res://data/heroes/dodo.tres"), load("res://data/modes/aventura.tres"))
	assert_not_null(BattleScene.LESSONS.next_for(GameState.progress))
	GameState.progress.level = BattleScene.LESSONS.last_level + 1
	assert_null(BattleScene.LESSONS.next_for(GameState.progress))


## Em 2x correm os golpes. O menu e a saída voltam ao tempo de antes.
func test_the_fast_battle_only_hurries_the_blows() -> void:
	Settings.data.has_fast_battles = true
	var scene := _open(&"dodo", [_enemy("gosma_de_musgo", 1.0)])
	var interface: BattleUI = scene.get_node("BattleUI")
	await _menu(interface.menu)
	assert_eq(Engine.time_scale, FAST, "o menu não")
	_press(interface.menu, &"ui_accept")
	assert_eq(Engine.time_scale, FAST * BattleScene.FAST_SPEED)
	Settings.data.has_fast_battles = false
	Settings.changed.emit()
	assert_eq(Engine.time_scale, FAST, "desligar no meio vale na hora")
	Settings.data.has_fast_battles = true
	Settings.changed.emit()
	while not (interface.get_node("Screen/Ending") as Control).visible:
		await get_tree().process_frame
	assert_eq(Engine.time_scale, FAST, "o fim da luta não")
	scene._animate(true)
	scene.get_parent().remove_child(scene)
	assert_eq(Engine.time_scale, FAST, "sair no meio não deixa o mapa acelerado")
	scene.queue_free()
	Settings.data.has_fast_battles = false


func test_the_balloon_lasts_the_same_in_a_fast_battle() -> void:
	var balloon := SpeechBalloon.new()
	add_child_autofree(balloon)
	balloon.set_process(false)
	var seconds: float = balloon.say("Oi", Vector2.ZERO)
	balloon.pace = BattleScene.FAST_SPEED
	balloon._process(seconds)
	assert_true(balloon.visible)
	balloon._process(seconds)
	assert_false(balloon.visible)


## O botão na hora chega à regra: o golpe sai mais forte, e a tela diz por quê.
func test_a_press_on_time_makes_the_blow_stronger() -> void:
	var dealt: Array[float] = []
	for presses: bool in [false, true]:
		var scene := _open(&"dodo", [_enemy("gosma_de_musgo", 900.0)])
		var interface: BattleUI = scene.get_node("BattleUI")
		await _menu(interface.menu)
		scene.battle._calculator._config = scene.battle._config.duplicate()
		scene.battle._calculator._config.min_variation = 1.0
		scene.battle._calculator._config.max_variation = 1.0
		_press(interface.menu, &"ui_accept")
		if interface.menu.visible:
			_press(interface.menu, &"ui_accept")
		assert_true(interface._ring._is_open)
		assert_eq(scene.battle.enemies[0].life, 900.0, "o dano espera o botão")
		while not interface._ring._has_landed:
			await get_tree().process_frame
		if presses:
			_press(interface._ring, &"ui_accept")
			var texts: Array = interface._screen.get_children().filter(
				func(node: Node) -> bool: return node is Label and (node as Label).text == BattleScene.ON_TIME_TEXT
			)
			assert_eq(texts.size(), 1)
		await _menu(interface.menu)
		dealt.append(900.0 - scene.battle.enemies[0].life)
		scene.free()
	assert_almost_eq(dealt[1], dealt[0] * BattleScene.CONFIG.on_time_attack, 0.01)


func test_turned_off_there_is_no_ring() -> void:
	Settings.data.has_timed_press = false
	var scene := _open(&"dodo", [_enemy("gosma_de_musgo", 900.0)])
	scene.teaches = true
	var interface: BattleUI = scene.get_node("BattleUI")
	assert_false(scene.battle.waits_for_press)
	assert_eq(BattleScene.LESSONS.next_for(GameState.progress, false).id, &"licao_luta_basico")
	GameState.progress.clear(&"licao_luta_basico")
	assert_eq(BattleScene.LESSONS.next_for(GameState.progress, false).id, &"licao_luta_heroi")
	scene.teaches = false
	await _menu(interface.menu)
	_press(interface.menu, &"ui_accept")
	assert_false(interface._ring._is_open)
	await _menu(interface.menu)
	Settings.data.has_timed_press = true
	Settings.changed.emit()
	assert_true(scene.battle.waits_for_press, "ligar no meio vale na hora")
