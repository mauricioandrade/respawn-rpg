extends GutTest
## A lista da fogueira: a receita e a descrição de cada fusão cabem no espaço de baixo.

const HEROES: Array[StringName] = [&"dodo", &"binga", &"daniel", &"gustavo", &"serginho", &"rael", &"mauricio", &"anderson", &"pedro"]


func after_each() -> void:
	GameState.reset()


func test_every_fusion_fits_the_campfire_screen(id: StringName = use_parameters(HEROES)) -> void:
	var hero: HeroData = load("res://data/heroes/%s.tres" % id)
	GameState.begin(hero, load("res://data/modes/aventura.tres"))
	for skill: SkillData in hero.battle.later_skills:
		GameState.progress.learn(skill)
	var screen: CanvasLayer = load("res://scenes/ui/skills_ui.tscn").instantiate()
	add_child_autofree(screen)
	screen.open()
	await wait_process_frames(2)
	var details: Label = screen.get_node("Panel/Details")
	var known: int = GameState.progress.known_skills().size()
	for i: int in hero.battle.fusions.size():
		screen._on_pointed(known + i)
		assert_string_contains(details.text, "+")
		assert_lte(details.get_line_count() * details.get_line_height(), int(details.size.y), hero.battle.fusions[i].result.display_name)
