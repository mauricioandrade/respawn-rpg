extends GutTest

const CONFIG: CombatConfig = preload("res://data/combat_config.tres")
const SEED: int = 7
const SAMPLES: int = 1000


func _calculator(config: CombatConfig = CONFIG) -> DamageCalculator:
	var rng := RandomNumberGenerator.new()
	rng.seed = SEED
	return DamageCalculator.new(config, rng)


# Variação travada em 1 para conferir a conta exata.
func _exact_calculator() -> DamageCalculator:
	var config := CombatConfig.new()
	config.minimum_damage = 1.0
	config.min_variation = 1.0
	config.max_variation = 1.0
	return _calculator(config)


func test_config_matches_gdd() -> void:
	assert_eq(CONFIG.minimum_damage, 1.0)
	assert_eq(CONFIG.min_variation, 0.95)
	assert_eq(CONFIG.max_variation, 1.05)


func test_base_formula() -> void:
	# Faísca do Binga no Javali de Musgo: 32 * 36 / (36 + 18)
	assert_almost_eq(_exact_calculator().calculate(32.0, 36.0, 18.0), 21.3333, 0.001)


func test_element_multiplies_damage() -> void:
	assert_almost_eq(_exact_calculator().calculate(32.0, 36.0, 18.0, 2.0), 42.6667, 0.001)


func test_mode_multiplies_damage() -> void:
	# Javali contra o Binga no modo História: 36 * 30 / (30 + 14) * 0,75
	assert_almost_eq(_exact_calculator().calculate(36.0, 30.0, 14.0, 1.0, 0.75), 18.4091, 0.001)


func test_damage_is_never_below_minimum() -> void:
	assert_eq(_calculator().calculate(1.0, 1.0, 999.0), 1.0)


func test_variation_stays_in_range_and_varies() -> void:
	var calculator := _calculator()
	var lowest: float = INF
	var highest: float = -INF
	for i: int in SAMPLES:
		# Ataque igual à defesa: a base é exatamente 100.
		var damage: float = calculator.calculate(200.0, 10.0, 10.0)
		lowest = minf(lowest, damage)
		highest = maxf(highest, damage)
	assert_between(lowest, 95.0, 96.0)
	assert_between(highest, 104.0, 105.0)


func test_same_seed_gives_same_sequence() -> void:
	var first := _calculator()
	var second := _calculator()
	for i: int in 20:
		assert_eq(first.calculate(32.0, 36.0, 18.0), second.calculate(32.0, 36.0, 18.0))
