class_name BattleMenu
extends Control
## Lista de escolhas da batalha. Devolve a ação pronta em action_chosen.

signal action_chosen(action: BattleAction)
signal target_pointed(index: int)
signal description_changed(text: String)

const ROW: int = 11
const GOLD_LIGHT := Color("ffe27a")
const MUTED := Color("b8bed8")
const DISABLED := Color("5a6592")
const NO_TARGET: int = -1


class Option:
	var label: String
	var description: String
	var choose: Callable
	var is_enabled: bool
	var target: int = NO_TARGET

	func _init(text: String, details: String, action: Callable, enabled: bool = true) -> void:
		label = text
		description = details
		choose = action
		is_enabled = enabled


var _battle: Battle
var _options: Array[Option] = []
var _index: int = 0
var _labels: Array[Label] = []
var _back: Callable


func setup(battle: Battle) -> void:
	_battle = battle


func open() -> void:
	show()
	_show_root()


func close() -> void:
	hide()
	target_pointed.emit(NO_TARGET)
	description_changed.emit("")


func _unhandled_input(event: InputEvent) -> void:
	if not is_visible_in_tree():
		return
	if event.is_action_pressed("move_up"):
		_select(posmod(_index - 1, _options.size()))
	elif event.is_action_pressed("move_down"):
		_select(posmod(_index + 1, _options.size()))
	elif event.is_action_pressed("ui_accept") or event.is_action_pressed("interact"):
		_confirm()
	elif event.is_action_pressed("ui_cancel") and _back.is_valid():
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
	_show_options([
		Option.new(attack.display_name, SkillText.describe(attack, _battle.hero.data.gauge), _pick_skill.bind(attack)),
		Option.new("Habilidade", "Golpes da sua classe.", _show_skills),
		Option.new("Item", "Usa algo da bolsa." if has_items else "A bolsa está vazia.", _show_items, has_items),
		Option.new("Defender", "Recebe menos da metade do dano neste turno.", _choose.bind(BattleAction.defend())),
		Option.new("Fugir", flee_text, _choose.bind(BattleAction.flee()), can_flee),
	], Callable())


func _show_skills() -> void:
	var options: Array[Option] = []
	for skill: SkillData in _battle.hero.data.skills:
		var details: String = SkillText.describe(skill, _battle.hero.data.gauge)
		var is_ready: bool = _targets().any(
			func(target: int) -> bool: return _battle.is_valid(BattleAction.use_skill(skill, target))
		)
		if not _battle.hero.has_room_for(skill.summon):
			details = "Já há %d em campo." % skill.summon.limit
		elif skill.intent_effect != SkillData.IntentEffect.NONE and _battle.hero.can_pay(skill) and not is_ready:
			details = "Não pega duas vezes seguidas."
		options.append(Option.new(skill.display_name, details, _pick_skill.bind(skill), is_ready))
	_show_options(options, _show_root)


func _show_items() -> void:
	var options: Array[Option] = []
	for item: ItemData in _battle.items:
		var action := BattleAction.use_item(item)
		var details: String = "Cura %d%% da vida." % roundi(item.life_ratio * 100.0)
		var text: String = "%s x%d" % [item.display_name, _battle.items[item]]
		options.append(Option.new(text, details, _choose.bind(action), _battle.is_valid(action)))
	_show_options(options, _show_root)


func _pick_skill(skill: SkillData) -> void:
	var targets: Array[int] = _targets()
	if not skill.needs_target() or targets.size() == 1:
		_choose(BattleAction.use_skill(skill, targets[0]))
		return
	var options: Array[Option] = []
	for target: int in targets:
		var action := BattleAction.use_skill(skill, target)
		# Só o primeiro nome, para caber na coluna.
		var short_name: String = _battle.enemies[target].data.display_name.get_slice(" ", 0)
		var option := Option.new(short_name, _target_text(skill, target), _choose.bind(action), _battle.is_valid(action))
		option.target = target
		options.append(option)
	_show_options(options, _show_root)


# A flecha torta não acerta quem ele mira: a caixa diz quem ela vai acertar.
func _target_text(skill: SkillData, target: int) -> String:
	if not skill.follows_aim or _battle.hero.aim() != BattleHero.Aim.CROOKED:
		return "Quem recebe o golpe?"
	var hit: BattleEnemy = _battle.enemies[_battle.ricochet_target(target)]
	return "Torta: vai bater em %s." % hit.data.display_name


func _targets() -> Array[int]:
	var alive: Array[int] = []
	for i: int in _battle.enemies.size():
		if _battle.enemies[i].is_alive():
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
	for i: int in options.size():
		var label := Label.new()
		label.position = Vector2(0, i * ROW)
		label.size = Vector2(size.x, ROW)
		label.mouse_filter = MOUSE_FILTER_STOP
		label.mouse_entered.connect(_select.bind(i))
		label.gui_input.connect(_on_label_input.bind(i))
		add_child(label)
		_labels.append(label)
	_select(0)


func _select(index: int) -> void:
	_index = index
	for i: int in _options.size():
		_labels[i].text = ("> " if i == index else "  ") + _options[i].label
		var color: Color = GOLD_LIGHT if i == index else MUTED
		_labels[i].add_theme_color_override("font_color", color if _options[i].is_enabled else DISABLED)
	description_changed.emit(_options[index].description)
	target_pointed.emit(_options[index].target)


func _confirm() -> void:
	if _options[_index].is_enabled:
		_options[_index].choose.call()


func _on_label_input(event: InputEvent, index: int) -> void:
	var button := event as InputEventMouseButton
	if button != null and button.pressed and button.button_index == MOUSE_BUTTON_LEFT:
		_select(index)
		_confirm()
