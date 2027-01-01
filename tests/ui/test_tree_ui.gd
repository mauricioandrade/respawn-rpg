extends GutTest
## A tela da árvore: acender, refazer, o que fica escondido e se tudo cabe.

const HEROES: Array[String] = ["binga", "dodo", "daniel", "gustavo", "serginho", "rael", "mauricio", "anderson", "pedro"]

var _screen: TreeUI
var _tree: SkillTree


func after_each() -> void:
	GameState.reset()


func _open(id: String = "binga", level: int = 20, knows_all: bool = true) -> void:
	GameState.begin(load("res://data/heroes/%s.tres" % id), load("res://data/modes/aventura.tres"))
	var progress: HeroProgress = GameState.progress
	progress.level = level
	progress.learn(progress.known_skills()[0])
	if knows_all:
		for skill: SkillData in GameState.hero.battle.later_skills:
			progress.learn(skill)
		for fusion: FusionData in GameState.hero.battle.fusions:
			progress.learn(fusion.result)
	progress.carry(null)
	_tree = progress.tree
	_screen = (load("res://scenes/ui/tree_ui.tscn") as PackedScene).instantiate()
	add_child_autofree(_screen)
	_screen.open()


func _press(action: StringName, times: int = 1) -> void:
	for i: int in times:
		var event := InputEventAction.new()
		event.action = action
		event.pressed = true
		_screen._unhandled_input(event)


func test_lights_a_whole_branch_and_shows_the_points() -> void:
	_open()
	assert_eq(_screen._points.text, "Pontos: 10")
	for i: int in 4:
		assert_true(_screen._action.text.begins_with("> Acender"), _screen._action.text)
		_press(&"ui_accept")
		assert_eq(_tree.lit_in(_tree.branches()[0]), i + 1)
		assert_false(_screen._after.visible, "aceso, não há depois")
		if i < 3:
			_press(&"move_down")
	assert_eq(_screen._points.text, "Pontos: 3")
	assert_eq(_screen._note.text, TreeUI.MASTERY)


func test_reset_asks_first() -> void:
	_open()
	_press(&"ui_accept")
	_press(&"ui_accept")
	assert_eq(_tree.points(), 9, "a primeira só pergunta")
	assert_string_contains(_screen._action.text, TreeUI.RESET_SURE)
	_press(&"move_down")
	_press(&"move_up")
	assert_string_contains(_screen._action.text, TreeUI.RESET, "sair do nó cancela")
	_press(&"ui_accept", 2)
	assert_eq(_tree.points(), 10)


func test_a_node_out_of_order_refuses() -> void:
	_open()
	_press(&"move_down")
	_press(&"ui_accept")
	assert_eq(_tree.points(), 10)
	assert_eq(_screen._action.text, "Acenda antes o de cima")


func test_without_points_it_says_so() -> void:
	_open("binga", 1)
	_press(&"ui_accept")
	assert_eq(_tree.points(), 0)
	assert_eq(_screen._action.text, "Faltam pontos")


func test_unknown_skills_stay_hidden_with_the_recipe() -> void:
	_open("binga", 6, false)
	_press(&"move_right")
	_press(&"move_down")
	assert_eq(_screen._title.text, "???")
	assert_eq(_screen._note.text, "??? + Faísca")
	assert_false(_screen._after.visible)
	_press(&"move_down", 2)
	assert_eq(_screen._title.text, "???", "a Maestria do Fogo espera a Bituca Acesa")
	assert_eq((_screen._slots[1][3] as TreeSlot)._name.text, "???")


func test_moving_goes_around() -> void:
	_open()
	_press(&"move_left")
	assert_eq(_screen._column, 2)
	_press(&"move_up")
	assert_eq(_screen._row, 3)
	_press(&"ui_cancel")
	assert_false(_screen.visible)


func test_everything_fits(id: String = use_parameters(HEROES)) -> void:
	_open(id)
	for column: int in 3:
		for row: int in 4:
			_screen._select(column, row)
			var node: TreeNodeData = _tree.branches()[column].nodes[row]
			assert_not_null(node.icon, node.display_name)
			for text: String in [node.before, node.after]:
				assert_ne(text, "", node.display_name)
				_screen._before.text = text
				assert_between(_screen._before.get_line_count(), 1, 3, text)
			var slot: TreeSlot = _screen._slots[column][row]
			var right: float = _screen._nodes.position.x + slot.position.x + slot._name.position.x + slot._name.get_minimum_size().x
			assert_lte(right, _screen._nodes.position.x + column * TreeUI.COLUMN + TreeUI.COLUMN if column < 2 else 460.0, node.title())
			assert_lte(_screen._title.get_minimum_size().x + _screen._note.get_minimum_size().x + 8.0, 444.0, node.display_name)


## As descrições melhoradas também cabem no quadro da luta.
func test_improved_descriptions_fit(id: String = use_parameters(HEROES)) -> void:
	_open(id)
	var label: Label = _screen._before
	for branch: TreeBranchData in _tree.branches():
		_tree.reset()
		for i: int in 4:
			_tree.light(branch)
		for skill: SkillData in GameState.progress.known_skills():
			label.text = SkillText.describe(_tree.improved(skill), GameState.progress.stats)
			assert_lte(label.get_line_count(), 5, skill.display_name)


func test_the_campfire_only_offers_the_tree_to_who_has_one() -> void:
	for case: Array in [["binga", 6], ["pedro", 6], ["", 5]]:
		var hero: HeroData = load("res://data/heroes/%s.tres" % (case[0] if case[0] != "" else "pedro"))
		if case[0] == "":
			hero = hero.duplicate()
			hero.battle = hero.battle.duplicate()
			hero.battle.tree_branches = [] as Array[TreeBranchData]
		GameState.begin(hero, load("res://data/modes/aventura.tres"))
		var menu: CampfireMenu = (load("res://scenes/ui/campfire_menu.tscn") as PackedScene).instantiate()
		add_child_autofree(menu)
		menu.open()
		assert_eq(menu._choices.size(), case[1], case[0])
		assert_eq(CampfireMenu.ROWS[menu._choices.back()], "Sair")
