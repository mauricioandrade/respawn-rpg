class_name BattleMenu
extends Control
## Lista de escolhas da batalha. Devolve a ação pronta em action_chosen.

signal action_chosen(action: BattleAction)
signal target_pointed(index: int)
signal description_changed(text: String)
## Desenho da habilidade apontada, ou null.
signal icon_changed(icon: Texture2D)

const ROW: int = 11
## Com o óleo no chão são seis opções, e elas se apertam para caber no painel.
const TIGHT_ROW: int = 9
const ROOMY_OPTIONS: int = 5
const GOLD_LIGHT := Color("ffe27a")
const MUTED := Color("b8bed8")
const DISABLED := Color("5a6592")
const NO_TARGET: int = -1
const BANNED: String = "Proibido!"
## Nome inteiro de quem está na mira e, embaixo, a pergunta.
const TARGET_TEXT: String = "%s\n%s"
const OUT_OF_REACH: String = "Ninguém ao alcance."
const COMBO_TEXTS: Dictionary[CardHand.Combo, String] = {
	CardHand.Combo.ALL_SAME: "\nTrinca: em dobro!",
	CardHand.Combo.ALL_DIFFERENT: "\nTrês cores: acerta todos!",
}


class Option:
	var label: String
	var description: String
	var choose: Callable
	var is_enabled: bool
	var target: int = NO_TARGET
	## Cor do texto quando não está escolhida.
	var color: Color = MUTED
	var icon: Texture2D

	func _init(text: String, details: String, action: Callable, enabled: bool = true) -> void:
		label = text
		description = details
		choose = action
		is_enabled = enabled


var _battle: Battle
var _ground: FloorData
var _options: Array[Option] = []
var _index: int = 0
var _labels: Array[Label] = []
var _back: Callable


func setup(battle: Battle, ground: FloorData) -> void:
	_battle = battle
	_ground = ground


func open() -> void:
	show()
	_show_root()


func close() -> void:
	hide()
	target_pointed.emit(NO_TARGET)
	description_changed.emit("")
	icon_changed.emit(null)


func _unhandled_input(event: InputEvent) -> void:
	if not is_visible_in_tree():
		return
	if event.is_action_pressed("move_up"):
		_point_to(posmod(_index - 1, _options.size()))
	elif event.is_action_pressed("move_down"):
		_point_to(posmod(_index + 1, _options.size()))
	elif event.is_action_pressed("ui_accept") or event.is_action_pressed("interact"):
		_confirm()
	elif event.is_action_pressed("ui_cancel") and _back.is_valid():
		MenuSounds.back()
		_back.call()
	else:
		return
	get_viewport().set_input_as_handled()


func _show_root() -> void:
	var attack: SkillData = _battle.hero.data.basic_attack
	var can_flee: bool = _battle.can_flee()
	var flee_text: String = "Gasta o turno todo." if can_flee else "Só no começo do turno."
	if _battle.enemies.any(func(enemy: BattleEnemy) -> bool: return enemy.data.is_boss):
		flee_text = "Não dá para fugir de um chefe."
	var has_items: bool = _battle.items.values().any(func(amount: int) -> bool: return amount > 0)
	var can_use_items: bool = not _battle.has_ban(EnemyPhaseData.Ban.ITEM)
	var can_use_skills: bool = not _battle.has_ban(EnemyPhaseData.Ban.SKILLS)
	var can_defend: bool = not _battle.has_ban(EnemyPhaseData.Ban.DEFEND)
	var item_text: String = "Usa algo da bolsa." if has_items else "A bolsa está vazia."
	var can_attack: bool = _is_ready(attack)
	var attack_text: String = SkillText.describe(attack, _battle.hero.data) if can_attack else OUT_OF_REACH
	var options: Array[Option] = [
		Option.new(attack.display_name, attack_text, _pick_skill.bind(attack), can_attack),
		Option.new("Habilidade", "Golpes da sua classe." if can_use_skills else BANNED, _show_skills, can_use_skills),
		Option.new("Item", item_text if can_use_items else BANNED, _show_items, has_items and can_use_items),
		Option.new("Defender", "Recebe menos da metade do dano neste turno." if can_defend else BANNED, _choose.bind(BattleAction.defend()), can_defend),
		Option.new("Fugir", flee_text, _choose.bind(BattleAction.flee()), can_flee),
	]
	options[0].icon = attack.icon
	# Só aparece com óleo no chão, e por último, para as outras não mudarem de lugar.
	if _battle.is_valid(BattleAction.light()):
		var light_text: String = _ground.light_description % _ground.burn_turns
		var light := Option.new(_ground.light_name, light_text, _choose.bind(BattleAction.light()))
		light.color = EnemyPlate.HEAVY
		options.append(light)
	_show_options(options, Callable())


func _show_skills() -> void:
	var options: Array[Option] = []
	for skill: SkillData in _battle.hero.data.skills:
		var details: String = SkillText.describe(skill, _battle.hero.data)
		if _battle.hero.is_free(skill) and not skill.is_free:
			details += "\nNão gasta ação."
		var is_ready: bool = _is_ready(skill) or skill.variants.any(_is_ready)
		if skill == _battle.hero.locked_skill:
			details = "Indeferida! Faltam %d turnos." % _battle.hero.locked_turns_left
		elif skill.is_once_per_battle and skill.id in _battle.hero.spent_skills:
			details = "Já usou nesta luta."
		elif not _battle.hero.has_room_for(skill.summon):
			details = "Já há %d em campo." % skill.summon.limit
		elif (skill.summon_strength > 0.0 and skill.summon == null or skill.takes_summon) and _battle.hero.summons.is_empty():
			details = "Chame um espírito antes."
		elif skill.makes_next_free and _battle.hero.credit != null or skill.next_card_multiplier > 1.0 and _battle.hero.charge != null:
			details = "Já está valendo."
		elif skill.flushes_drinks() and _battle.hero.drinks.is_empty():
			details = "Não há nada para limpar: beba uma fórmula antes."
		elif skill.curse != null and skill.curse.burst_power > 0.0 and _battle.hero.can_pay(skill) and not is_ready and not _targets().is_empty():
			details = "Já está no alvo." if skill.needs_target() else "Já está em todos."
		elif skill.required_status != &"" and _battle.hero.can_pay(skill) and not is_ready:
			details = "Ninguém está %s." % (load(BattleScene.STATUS_PATH % skill.required_status) as StatusData).display_name
		elif skill.scope != SkillData.Scope.HERO and _targets().is_empty() and not is_ready:
			details = OUT_OF_REACH
		elif skill.intent_effect != SkillData.IntentEffect.NONE and _battle.hero.can_pay(skill) and not is_ready:
			details = "Não pega duas vezes seguidas." if not skill.spares_spells else "Não pega em magia, nem duas vezes seguidas."
		elif skill.card_use == SkillData.CardUse.KEEP and _battle.hero.hand.sleeve != null:
			details = "A manga já tem uma carta."
		elif skill.card_use == SkillData.CardUse.PLAY_WITH_SLEEVE and _battle.hero.hand.sleeve == null:
			details = "Guarde uma carta na manga antes."
		elif skill.card_use == SkillData.CardUse.REPEAT and _battle.hero.hand.last_played == null:
			details = "Jogue uma carta antes."
		elif skill.marks_needed > 0 and _battle.hero.can_pay(skill) and not is_ready:
			details = "Precisa de alguém com %d de %s." % [skill.marks_needed, _battle.hero.data.marks.display_name]
		options.append(_skill_option(skill, details, is_ready))
	_show_options(options, _show_root)


func _skill_option(skill: SkillData, details: String, is_ready: bool) -> Option:
	var option := Option.new(skill.display_name, details, _pick_skill.bind(skill), is_ready)
	option.icon = skill.icon
	return option


func _is_ready(skill: SkillData) -> bool:
	return _battle.valid_actions().any(func(action: BattleAction) -> bool: return action.skill == skill)


func _show_variants(skill: SkillData) -> void:
	var options: Array[Option] = []
	for variant: SkillData in skill.variants:
		var details: String = SkillText.describe(variant, _battle.hero.data)
		options.append(_skill_option(variant, details, _is_ready(variant)))
	_show_options(options, _show_skills)


func _show_cards(skill: SkillData) -> void:
	var hand: CardHand = _battle.hero.hand
	var places: Array = range(hand.cards.size())
	var plays: bool = skill.card_use != SkillData.CardUse.KEEP
	var plays_sleeve: bool = skill.card_use == SkillData.CardUse.PLAY_WITH_SLEEVE
	if plays and not plays_sleeve and hand.sleeve != null:
		places.append(CardHand.SLEEVE)
	var options: Array[Option] = []
	for place: int in places:
		var card: CardData = hand.at(place)
		var text: String = "Manga: " + card.display_name if place == CardHand.SLEEVE else card.display_name
		var details: String = _battle.hero.data.card_skill(card).description
		var pick: Callable = _choose.bind(BattleAction.use_skill(skill, 0, place))
		if plays:
			var combo: CardHand.Combo = hand.combo_with(card)
			details += COMBO_TEXTS.get(combo, "")
			if skill.card_use == SkillData.CardUse.PLAY_NEXT:
				details += "\nDepois sai a %s." % hand.next().display_name
			elif plays_sleeve:
				details += "\nDepois sai a %s da manga." % hand.sleeve.display_name
			# Quem acerta todos não precisa escolher um, a não ser que venha outra carta atrás.
			var hits_all: bool = combo == CardHand.Combo.ALL_DIFFERENT and skill.card_use == SkillData.CardUse.PLAY
			pick = _pick_target.bind(skill, place, not hits_all)
		var option := Option.new(text, details, pick)
		option.color = card.color
		option.icon = card.skill.icon
		options.append(option)
	_show_options(options, _show_root)


func _show_items() -> void:
	var options: Array[Option] = []
	for item: ItemData in _battle.items:
		var targets: Array[int] = _targets()
		var target: int = targets[0] if item.needs_target() and not targets.is_empty() else 0
		var text: String = "%s x%d" % [item.display_name, _battle.items[item]]
		var details: String = item.describe(_battle.hero.data.item_life_bonus())
		var can_use: bool = _battle.is_valid(BattleAction.use_item(item, target))
		options.append(Option.new(text, details, _pick_item.bind(item), can_use))
	_show_options(options, _show_root)


func _pick_item(item: ItemData) -> void:
	var targets: Array[int] = _targets()
	if not item.needs_target() or targets.size() == 1:
		_choose(BattleAction.use_item(item, targets[0] if item.needs_target() else 0))
		return
	var options: Array[Option] = []
	for target: int in targets:
		var short_name: String = _battle.enemies[target].data.display_name.get_slice(" ", 0)
		var text: String = TARGET_TEXT % [_battle.enemies[target].data.display_name, "Quem recebe o %s?" % item.display_name]
		var option := Option.new(short_name, text, _choose.bind(BattleAction.use_item(item, target)))
		option.target = target
		options.append(option)
	_show_options(options, _show_items)


func _pick_skill(skill: SkillData) -> void:
	if not skill.variants.is_empty():
		_show_variants(skill)
	elif skill.needs_card():
		_show_cards(skill)
	else:
		_pick_target(skill, 0, skill.needs_target())


func _pick_target(skill: SkillData, card: int, needs_target: bool) -> void:
	var targets: Array[int] = _targets()
	# Sem ninguém ao alcance, só chega aqui a habilidade que acende o óleo: quem está no fundo vai subir.
	if targets.is_empty():
		targets = [_battle.enemies.find_custom(func(enemy: BattleEnemy) -> bool: return enemy.is_alive())]
	if not needs_target or targets.size() == 1:
		_choose(BattleAction.use_skill(skill, targets[0], card))
		return
	var options: Array[Option] = []
	for target: int in targets:
		var action := BattleAction.use_skill(skill, target, card)
		# Só o primeiro nome, para caber na coluna. O inteiro vai na caixa ao lado.
		var short_name: String = _battle.enemies[target].data.display_name.get_slice(" ", 0)
		var text: String = TARGET_TEXT % [_battle.enemies[target].data.display_name, _target_text(skill, target)]
		var option := Option.new(short_name, text, _choose.bind(action), _battle.is_valid(action))
		option.target = target
		option.icon = skill.icon
		options.append(option)
	_show_options(options, _show_root)


# A flecha torta não acerta quem ele mira: a caixa diz quem ela vai acertar.
func _target_text(skill: SkillData, target: int) -> String:
	if _battle.is_covered(target):
		return "Atrás do escudo: recebe só %d%% do golpe." % roundi(_battle.cover_of(target) * 100.0)
	if not skill.follows_aim or _battle.hero.aim() != BattleHero.Aim.CROOKED:
		return "Quem recebe o golpe?"
	var hit: BattleEnemy = _battle.enemies[_battle.ricochet_target(target)]
	return "Torta: vai bater em %s." % hit.data.display_name


func _targets() -> Array[int]:
	var alive: Array[int] = []
	for i: int in _battle.enemies.size():
		if _battle.can_reach(i):
			alive.append(i)
	return alive


func _choose(action: BattleAction) -> void:
	close()
	action_chosen.emit(action)


func _show_options(options: Array[Option], back: Callable) -> void:
	_options = options
	_back = back
	for label: Label in _labels:
		remove_child(label)
		label.queue_free()
	_labels.clear()
	var row: int = ROW if options.size() <= ROOMY_OPTIONS else TIGHT_ROW
	for i: int in options.size():
		var label := Label.new()
		label.position = Vector2(0, i * row)
		label.size = Vector2(size.x, row)
		label.mouse_filter = MOUSE_FILTER_STOP
		label.mouse_entered.connect(_point_to.bind(i))
		label.gui_input.connect(_on_label_input.bind(i))
		add_child(label)
		_labels.append(label)
	_select(0)


# Escolha do jogador; ao abrir uma lista, a primeira linha é apontada em silêncio.
func _point_to(index: int) -> void:
	if index != _index:
		MenuSounds.move()
	_select(index)


func _select(index: int) -> void:
	_index = index
	for i: int in _options.size():
		_labels[i].text = ("> " if i == index else "  ") + _options[i].label
		var color: Color = GOLD_LIGHT if i == index else _options[i].color
		_labels[i].add_theme_color_override("font_color", color if _options[i].is_enabled else DISABLED)
	description_changed.emit(_options[index].description)
	icon_changed.emit(_options[index].icon)
	target_pointed.emit(_options[index].target)


func _confirm() -> void:
	if not _options[_index].is_enabled:
		MenuSounds.denied()
		return
	MenuSounds.confirm()
	_options[_index].choose.call()


func _on_label_input(event: InputEvent, index: int) -> void:
	var button := event as InputEventMouseButton
	if button != null and button.pressed and button.button_index == MOUSE_BUTTON_LEFT:
		_select(index)
		_confirm()
