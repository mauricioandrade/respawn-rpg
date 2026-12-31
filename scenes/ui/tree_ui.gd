class_name TreeUI
extends PixelCanvas
## A árvore de habilidades: um ramo por coluna, e embaixo o que o nó escolhido muda.

signal _closed

const LIGHT_SOUND: AudioStream = preload("res://assets/sons/mundo/fusao.wav")
const COLUMN: float = 150.0
const ROW: float = 32.0
const MASTERY: String = "Maestria"
const UNKNOWN_TEXT: String = "Ainda falta aprender a habilidade deste nó."
const RESET: String = "Refazer a árvore, de graça"
const RESET_SURE: String = "Apagar tudo e devolver os pontos?"

var _tree: SkillTree
## Uma lista por ramo, de cima para baixo.
var _slots: Array[Array] = []
var _column: int = 0
var _row: int = 0
# Já apertou uma vez em refazer.
var _is_reset_asked: bool = false

@onready var _hero_name: Label = $Panel/HeroName
@onready var _level: Label = $Panel/Level
@onready var _points: Label = $Panel/Points
@onready var _nodes: Control = $Panel/Nodes
@onready var _title: Label = $Panel/Title
@onready var _note: Label = $Panel/Note
@onready var _before: Label = $Panel/Before
@onready var _after_title: Label = $Panel/AfterTitle
@onready var _after: Label = $Panel/After
@onready var _action: Label = $Panel/Action


static func points_text(amount: int) -> String:
	return "%d %s" % [amount, "ponto" if amount == 1 else "pontos"]


func _ready() -> void:
	super()
	hide()
	_action.gui_input.connect(_on_action_input)


## Use com await: volta quando o jogador sai da árvore.
func open() -> void:
	_tree = GameState.progress.tree
	_hero_name.text = GameState.hero_or_default().display_name
	_level.position.x = _hero_name.position.x + _hero_name.get_minimum_size().x + 16.0
	_level.text = "Nível %d" % GameState.progress.level
	_build()
	_point_at_open_node()
	show()
	await _closed


func _unhandled_input(event: InputEvent) -> void:
	if not visible or event.is_echo():
		return
	if event.is_action_pressed("move_left"):
		_move_to(posmod(_column - 1, _slots.size()), _row)
	elif event.is_action_pressed("move_right"):
		_move_to(posmod(_column + 1, _slots.size()), _row)
	elif event.is_action_pressed("move_up"):
		_move_to(_column, posmod(_row - 1, _slots[_column].size()))
	elif event.is_action_pressed("move_down"):
		_move_to(_column, posmod(_row + 1, _slots[_column].size()))
	elif event.is_action_pressed("interact") or event.is_action_pressed("ui_accept"):
		_confirm()
	elif event.is_action_pressed("ui_cancel"):
		_close()
	else:
		return
	get_viewport().set_input_as_handled()


func _build() -> void:
	for child: Node in _nodes.get_children():
		_nodes.remove_child(child)
		child.queue_free()
	_slots.clear()
	for branch: TreeBranchData in _tree.branches():
		var left: float = _slots.size() * COLUMN
		_add_heading(branch, left)
		var column: Array[TreeSlot] = []
		for i: int in branch.nodes.size():
			var slot := TreeSlot.new(branch, i, _tree.cost_of(branch, branch.nodes[i]))
			slot.position = Vector2(left, 13.0 + i * ROW)
			slot.gui_input.connect(_on_slot_input.bind(_slots.size(), i))
			_nodes.add_child(slot)
			column.append(slot)
		_slots.append(column)


func _add_heading(branch: TreeBranchData, left: float) -> void:
	var heading := Label.new()
	heading.text = branch.display_name
	heading.position.x = left
	heading.add_theme_color_override("font_color", branch.color)
	_nodes.add_child(heading)
	var line := ColorRect.new()
	line.color = TreeSlot.LINE
	line.position = Vector2(left + heading.get_minimum_size().x + 6.0, 4)
	line.size = Vector2(left + 138.0 - line.position.x, 1)
	line.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_nodes.add_child(line)


# Começa no primeiro que dá para acender agora; sem nenhum, no ramo mais avançado.
func _point_at_open_node() -> void:
	var branch: TreeBranchData = _tree.leading_branch()
	if branch == null or not _tree.can_light(branch):
		var open_at: int = _tree.branches().find_custom(_tree.can_light)
		if open_at >= 0:
			branch = _tree.branches()[open_at]
	_column = maxi(0, _tree.branches().find(branch))
	branch = _tree.branches()[_column]
	_select(_column, mini(_tree.lit_in(branch), branch.nodes.size() - 1))


func _move_to(column: int, row: int) -> void:
	if column != _column or row != _row:
		MenuSounds.move()
		_select(column, row)


func _select(column: int, row: int) -> void:
	_column = column
	_row = row
	_is_reset_asked = false
	_refresh()


func _refresh() -> void:
	var points: int = _tree.points()
	_points.text = "Pontos: %d" % points
	_points.add_theme_color_override("font_color", ShopUI.GOLD_LIGHT if points > 0 else ShopUI.MUTED)
	for column: int in _slots.size():
		for row: int in _slots[column].size():
			var slot: TreeSlot = _slots[column][row]
			slot.is_chosen = column == _column and row == _row
			slot.show_state(_state_of(_tree.branches()[column], row))
	_show_details()
	_show_action()


func _state_of(branch: TreeBranchData, row: int) -> TreeSlot.State:
	if row < _tree.lit_in(branch):
		return TreeSlot.State.LIT
	if not _tree.is_revealed(branch.nodes[row]):
		return TreeSlot.State.HIDDEN
	return TreeSlot.State.NEXT if row == _tree.lit_in(branch) else TreeSlot.State.LOCKED


func _show_details() -> void:
	var branch: TreeBranchData = _tree.branches()[_column]
	var node: TreeNodeData = branch.nodes[_row]
	var state: TreeSlot.State = _state_of(branch, _row)
	var is_mastery: bool = _row == branch.nodes.size() - 1
	_title.text = SkillText.UNKNOWN if state == TreeSlot.State.HIDDEN else node.display_name
	_title.add_theme_color_override("font_color", ShopUI.GOLD_LIGHT if is_mastery else branch.color)
	_note.text = _note_for(node, is_mastery)
	# Aceso, o de hoje já é o melhorado, e não há depois.
	_before.text = node.after if state == TreeSlot.State.LIT else node.before
	_after.text = node.after
	if state == TreeSlot.State.HIDDEN:
		_before.text = UNKNOWN_TEXT
	_after.visible = state in [TreeSlot.State.NEXT, TreeSlot.State.LOCKED]
	_after_title.visible = _after.visible


# Para o nó de uma fusão, a receita: a árvore também mostra o que falta para criá-la.
func _note_for(node: TreeNodeData, is_mastery: bool) -> String:
	if is_mastery:
		return MASTERY
	for fusion: FusionData in GameState.hero_or_default().battle.fusions:
		if fusion.result == node.needed_skill:
			return SkillText.recipe(fusion, GameState.progress.known_skills())
	return ""


func _show_action() -> void:
	var color: Color = ShopUI.GOLD_LIGHT
	if _can_light():
		var branch: TreeBranchData = _tree.branches()[_column]
		_action.text = "> Acender: " + points_text(_tree.cost_of(branch, branch.nodes[_row]))
	elif _can_reset():
		_action.text = "> " + (RESET_SURE if _is_reset_asked else RESET)
	else:
		_action.text = _refusal()
		color = ShopUI.DISABLED
	_action.add_theme_color_override("font_color", color)


func _can_light() -> bool:
	var branch: TreeBranchData = _tree.branches()[_column]
	return _row == _tree.lit_in(branch) and _tree.can_light(branch)


# Só em nó aceso, para ninguém apagar tudo procurando acender outro.
func _can_reset() -> bool:
	return _state_of(_tree.branches()[_column], _row) == TreeSlot.State.LIT


func _refusal() -> String:
	match _state_of(_tree.branches()[_column], _row):
		TreeSlot.State.HIDDEN:
			return "Falta aprender"
		TreeSlot.State.LOCKED:
			return "Acenda antes o de cima"
	return "Faltam pontos"


func _confirm() -> void:
	if _can_light():
		AudioBus.play(LIGHT_SOUND, 0.0, false)
		var lit: TreeSlot = _slots[_column][_row]
		_tree.light(_tree.branches()[_column])
		_refresh()
		lit.flash()
	elif _can_reset():
		MenuSounds.confirm()
		if _is_reset_asked:
			_tree.reset()
			_select(_column, 0)
		else:
			_is_reset_asked = true
			_show_action()
	else:
		MenuSounds.denied()


func _close() -> void:
	MenuSounds.back()
	hide()
	_closed.emit()


func _on_slot_input(event: InputEvent, column: int, row: int) -> void:
	if _is_click(event):
		_move_to(column, row)


func _on_action_input(event: InputEvent) -> void:
	if _is_click(event):
		_confirm()


func _is_click(event: InputEvent) -> bool:
	var button := event as InputEventMouseButton
	return button != null and button.pressed and button.button_index == MOUSE_BUTTON_LEFT
