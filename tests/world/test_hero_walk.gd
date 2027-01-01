extends GutTest
## A folha da caminhada: coluna 0 parado, oito quadros andando, um passo a cada meia volta.

const HEROES: Array[String] = ["binga", "dodo", "daniel", "gustavo", "serginho", "rael", "mauricio", "anderson", "pedro"]
const VARIANTS: Array[String] = ["", "_terra", "_furia", "_guarda", "_oficio"]
const FRAME := Vector2i(80, 96)


func _hero() -> Hero:
	var hero: Hero = load("res://scenes/world/hero.tscn").instantiate()
	add_child_autofree(hero)
	hero.stop()
	return hero


func test_every_sheet_has_all_frames() -> void:
	for hero: String in HEROES:
		for variant: String in VARIANTS:
			var sheet: Texture2D = load("res://assets/herois/%s%s.png" % [hero, variant])
			assert_eq(Vector2i(sheet.get_size()), FRAME * Vector2i(Hero.COLUMNS, 4), hero + variant)


func test_standing_still_uses_the_first_column() -> void:
	var hero := _hero()
	for facing: int in 4:
		hero.facing = facing as Facing.Direction
		assert_eq(hero._sprite.frame, facing * Hero.COLUMNS)


func test_walking_goes_through_the_whole_cycle() -> void:
	var hero := _hero()
	var seen: Array[int] = []
	var steps: Array[int] = []
	for i: int in Hero.CYCLE:
		hero._walk_time = (i + 0.5) / hero.walk.frames_per_second
		hero._show_frame()
		seen.append(hero._sprite.frame % Hero.COLUMNS)
		steps.append(hero._steps())
	assert_eq(seen, [1, 2, 3, 4, 5, 6, 7, 8] as Array[int])
	# O som do passo sai quando o pé toca o chão: quadros 2 e 6.
	assert_eq(steps, [0, 1, 1, 1, 1, 2, 2, 2] as Array[int])
