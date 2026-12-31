class_name ForgeUI
extends PixelCanvas
## A forja: um cartão por caminho, a arma de hoje ao lado de como ela fica e o que dá para fazer.

signal _closed

const HAMMER_SOUND: AudioStream = preload("res://assets/sons/mundo/martelo.wav")
const LEVELS: Array[String] = ["", "I", "II", "III"]
const LEAVE: String = "Sair"
const CASTLE: String = "No castelo"
const CARD_STEP: float = 117.0
const ACTION_STEP: float = 11.0
const MATERIAL_STEP: float = 30.0
const ICON_SIZE := Vector2(24, 24)


## Uma linha embaixo dos cartões.
class Action:
	var title: String
	var cost: String = ""
	var can_do: bool = true
	## O que ele responde quando não dá e quando fica pronto.
	var refusal: String = ""
	var reply: String = ""
	var run: Callable
	var weapon: WeaponData
	var weapon_title: String


var _forge: WeaponForge
var _talk: SmithTalk
var _can_rework: bool = false
var _cards: Array[ForgeCard] = []
var _index: int = 0
var _actions: Array[Action] = []
var _action: int = 0
var _titles: Array[Label] = []
var _costs: Array[Label] = []

@onready var _portrait: TextureRect = $Panel/Portrait
@onready var _name: Label = $Panel/SpeakerName
@onready var _speech: Label = $Panel/Speech
@onready var _card_row: Control = $Panel/Cards
@onready var _weapon_title: Label = $Panel/WeaponTitle
@onready var _before: ForgeSide = $Panel/Before
@onready var _after: ForgeSide = $Panel/After
@onready var _action_list: Control = $Panel/Actions
@onready var _materials: Control = $Panel/Materials


func _ready() -> void:
	super()
	hide()


## Use com await: volta quando o jogador sai da forja.
func open(talk: SmithTalk, speaker: SpeakerData, greeting: String, can_rework: bool) -> void:
	_forge = GameState.progress.forge
	_talk = talk
	_can_rework = can_rework
	_portrait.texture = speaker.portrait
	_name.text = speaker.display_name
	_speech.text = greeting
	_build_cards()
	_choose(maxi(0, _forge.paths().find(_forge.path)))
	show()
	await _closed


func _unhandled_input(event: InputEvent) -> void:
	if not visible or event.is_echo():
		return
	if event.is_action_pressed("move_left"):
		_move_card(-1)
	elif event.is_action_pressed("move_right"):
		_move_card(1)
	elif event.is_action_pressed("move_up"):
		_point_at(posmod(_action - 1, _actions.size()))
	elif event.is_action_pressed("move_down"):
		_point_at(posmod(_action + 1, _actions.size()))
	elif event.is_action_pressed("interact") or event.is_action_pressed("ui_accept"):
		_confirm()
	elif event.is_action_pressed("ui_cancel"):
		_close()
	else:
		return
	get_viewport().set_input_as_handled()


func _build_cards() -> void:
	for card: ForgeCard in _cards:
		card.queue_free()
	_cards.clear()
	for path: WeaponPathData in _forge.paths():
		var card := ForgeCard.new(path)
		card.position.x = _cards.size() * CARD_STEP
		card.gui_input.connect(_on_card_input.bind(_cards.size()))
		_card_row.add_child(card)
		_cards.append(card)


func _move_card(step: int) -> void:
	MenuSounds.move()
	_choose(posmod(_index + step, _cards.size()))


func _choose(index: int) -> void:
	_index = index
	for i: int in _cards.size():
		_cards[i].is_chosen = i == index
		_cards[i].show_note(_note_for(_forge.paths()[i]))
	_actions = _actions_for(_forge.paths()[index])
	_build_actions()
	_show_materials()
	_select(0)


func _note_for(path: WeaponPathData) -> String:
	if path == _forge.path:
		return "Nível %s" % LEVELS[_forge.level]
	if _forge.path != null:
		return "Trocar" if _can_rework else CASTLE
	var step: ForgeStepData = _forge.next_step()
	return "+ 1 Alma" if path.needs_souls else "%d de %s" % [step.amount, step.material.short_name]


func _actions_for(path: WeaponPathData) -> Array[Action]:
	var actions: Array[Action] = []
	var level: int = _forge.level
	if _forge.path != null and path != _forge.path:
		var change: Action = _rework("Trocar de caminho", _forge.switch_to.bind(path), _forge.can_switch(path), _talk.switched)
		if _can_rework:
			change.cost = _relics(GameState.CONFIG.forge.relics_to_switch)
			if path.needs_souls and not _forge.path.needs_souls:
				change.cost += ", %d %s" % [level, "Alma" if level == 1 else "Almas"]
		_show_result(change, path, level, false)
		actions.append(change)
	else:
		var step: ForgeStepData = _forge.next_step()
		if step != null:
			var forging := Action.new()
			forging.title = "Forjar"
			forging.cost = "%d de %s" % [step.amount, step.material.short_name] + (", 1 Alma" if path.needs_souls else "")
			forging.can_do = _forge.can_forge(path)
			forging.refusal = _talk.no_material
			forging.reply = _talk.forged[level]
			forging.run = _forge.forge.bind(path)
			_show_result(forging, path, level + 1, _forge.is_tempered)
			actions.append(forging)
		if path == _forge.path and not _forge.is_tempered:
			var tempering: Action = _rework("Temperar", _forge.temper, _forge.can_temper(), _talk.tempered)
			if _can_rework:
				tempering.cost = _relics(GameState.CONFIG.forge.relics_to_temper)
			_show_result(tempering, path, level, true)
			actions.append(tempering)
	var leave := Action.new()
	leave.title = LEAVE
	leave.run = _close
	actions.append(leave)
	return actions


# O que só a forja do castelo faz.
func _rework(title: String, run: Callable, can_pay: bool, reply: String) -> Action:
	var action := Action.new()
	action.title = title
	action.cost = CASTLE
	action.can_do = _can_rework and can_pay
	action.refusal = _talk.no_material if _can_rework else _talk.only_castle
	action.reply = reply
	action.run = run
	return action


func _show_result(action: Action, path: WeaponPathData, level: int, is_tempered: bool) -> void:
	action.weapon = path.at(level, is_tempered)
	action.weapon_title = _title(path, level, is_tempered)


func _title(path: WeaponPathData, level: int, is_tempered: bool) -> String:
	return "%s %s%s" % [path.display_name, LEVELS[level], " com têmpera" if is_tempered else ""]


func _relics(amount: int) -> String:
	return "%d %s" % [amount, "Relíquia" if amount == 1 else "Relíquias"]


func _build_actions() -> void:
	for label: Label in _titles:
		label.queue_free()
	_titles.clear()
	_costs.clear()
	for i: int in _actions.size():
		var label := Label.new()
		# A última linha encosta sempre no mesmo lugar.
		label.position.y = _action_list.size.y - (_actions.size() - i) * ACTION_STEP
		label.size = Vector2(_action_list.size.x, ACTION_STEP)
		label.mouse_filter = Control.MOUSE_FILTER_STOP
		label.mouse_entered.connect(_point_at.bind(i))
		label.gui_input.connect(_on_action_input.bind(i))
		_action_list.add_child(label)
		_titles.append(label)
		var cost := Label.new()
		cost.text = _actions[i].cost
		cost.size = label.size
		cost.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
		cost.mouse_filter = Control.MOUSE_FILTER_IGNORE
		label.add_child(cost)
		_costs.append(cost)


func _point_at(index: int) -> void:
	if index != _action:
		MenuSounds.move()
	_select(index)


func _select(index: int) -> void:
	_action = index
	for i: int in _actions.size():
		_titles[i].text = ("> " if i == index else "  ") + _actions[i].title
		var color: Color = ShopUI.GOLD_LIGHT if i == index else ShopUI.MUTED
		if not _actions[i].can_do:
			color = ShopUI.DISABLED
		_titles[i].add_theme_color_override("font_color", color)
		_costs[i].add_theme_color_override("font_color", color)
	var plain: String = GameState.hero_or_default().plain_weapon
	var path: WeaponPathData = _forge.paths()[_index]
	_before.show_weapon(_forge.weapon(), plain)
	# Em "Sair" não há depois: fica só a arma de hoje.
	var result: WeaponData = _actions[index].weapon
	_after.visible = result != null
	if result != null:
		_after.show_weapon(result, plain)
		_weapon_title.text = _actions[index].weapon_title
	else:
		_weapon_title.text = _title(path, _forge.level, _forge.is_tempered) if path == _forge.path else path.display_name
	_weapon_title.add_theme_color_override("font_color", path.style.color)


func _show_materials() -> void:
	for child: Node in _materials.get_children():
		child.queue_free()
	var config: ForgeConfig = GameState.CONFIG.forge
	var step: ForgeStepData = _forge.next_step()
	if step == null:
		step = config.steps.back()
	_add_material(0, step.material, _forge.amount_of(step.material))
	_add_material(1, step.soul, _forge.amount_of(step.soul))
	# As relíquias valem igual: a figura é a da última que ele ganhou.
	var relics: Array[MaterialData] = config.materials.filter(
		func(material: MaterialData) -> bool: return material.kind == MaterialData.Kind.RELIC
	)
	var earned: Array[MaterialData] = relics.filter(
		func(material: MaterialData) -> bool: return _forge.amount_of(material) > 0
	)
	_add_material(2, relics[0] if earned.is_empty() else earned.back(), _forge.relics())


func _add_material(row: int, material: MaterialData, amount: int) -> void:
	var icon := TextureRect.new()
	icon.texture = material.icon
	icon.size = ICON_SIZE
	icon.position.y = row * MATERIAL_STEP
	icon.modulate = Color.WHITE if amount > 0 else Color(0.45, 0.45, 0.55)
	icon.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_materials.add_child(icon)
	var texts: Array[String] = [material.short_name, "Tem %d" % amount]
	for i: int in texts.size():
		var label := Label.new()
		label.text = texts[i]
		label.position = Vector2(28, row * MATERIAL_STEP + 2 + i * 11)
		if i == 0:
			label.add_theme_color_override("font_color", ShopUI.MUTED)
		_materials.add_child(label)


func _confirm() -> void:
	var action: Action = _actions[_action]
	if action.weapon == null:
		action.run.call()
	elif action.can_do:
		AudioBus.play(HAMMER_SOUND)
		action.run.call()
		_speech.text = action.reply
		_choose(_index)
		_cards[_index].flash()
	else:
		MenuSounds.denied()
		_speech.text = action.refusal


func _close() -> void:
	MenuSounds.back()
	hide()
	_closed.emit()


func _on_card_input(event: InputEvent, index: int) -> void:
	if _is_click(event) and index != _index:
		_move_card(index - _index)


func _on_action_input(event: InputEvent, index: int) -> void:
	if _is_click(event):
		_select(index)
		_confirm()


func _is_click(event: InputEvent) -> bool:
	var button := event as InputEventMouseButton
	return button != null and button.pressed and button.button_index == MOUSE_BUTTON_LEFT
