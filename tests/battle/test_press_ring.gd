extends GutTest
## O anel do No Ponto: só o primeiro aperto conta, e a janela é em segundos de verdade.

const CONFIG: CombatConfig = preload("res://data/combat_config.tres")
const STEP: float = 0.01

var _ring: PressRing
var _results: Array[bool] = []


func before_each() -> void:
	_results = []
	_ring = PressRing.new(CONFIG)
	add_child_autofree(_ring)
	_ring.set_process(false)


func _press() -> void:
	var event := InputEventAction.new()
	event.action = &"ui_accept"
	event.pressed = true
	_ring._unhandled_input(event)


## Golpe que acerta em hit segundos. presses: instantes dos apertos, no relógio de quem joga.
func _blow(hit: float, presses: Array[float], pace: float = 1.0) -> bool:
	var delay: float = _ring.begin(hit * pace, pace, func() -> Vector2: return Vector2.ZERO)
	var impact: float = hit + delay / pace
	var has_landed: bool = false
	var clock: float = 0.0
	while _results.is_empty() and clock < impact + 1.0:
		_ring._process(STEP * pace)
		clock += STEP
		for at: float in presses:
			if absf(at - clock) < STEP / 2.0:
				_press()
		if not has_landed and clock >= impact - STEP / 2.0:
			has_landed = true
			_land()
	return _results[0]


func _land() -> void:
	_results.append(await _ring.land())


func test_the_window_opens_before_and_closes_after_the_blow(
	case: Array = use_parameters([[0.80, false], [0.88, true], [1.0, true], [1.03, true], [1.1, false]])
) -> void:
	assert_eq(_blow(1.0, [case[0]] as Array[float]), case[1], "aperto em %.2f" % case[0])
	assert_false(_ring.visible)


func test_the_window_is_the_same_in_a_fast_battle(
	case: Array = use_parameters([[0.80, false], [0.88, true], [1.03, true], [1.1, false]])
) -> void:
	assert_eq(_blow(1.0, [case[0]] as Array[float], 2.0), case[1], "aperto em %.2f" % case[0])


func test_no_press_is_a_miss() -> void:
	assert_false(_blow(1.0, []))


func test_only_the_first_press_counts() -> void:
	assert_false(_blow(1.0, [0.7, 1.0]))


func test_a_press_before_the_ring_shows_does_not_count() -> void:
	assert_true(_blow(1.0, [0.2, 1.0]))


func test_quick_blows_wait_for_the_ring() -> void:
	assert_almost_eq(_ring.begin(0.2, 1.0, func() -> Vector2: return Vector2.ZERO), PressRing.LEAD - 0.2, 0.001)
	assert_true(_ring.visible)
	assert_almost_eq(_ring.begin(0.8, 2.0, func() -> Vector2: return Vector2.ZERO), 0.2, 0.001)
	assert_almost_eq(_ring.begin(0.8, 1.0, func() -> Vector2: return Vector2.ZERO), 0.0, 0.001)
