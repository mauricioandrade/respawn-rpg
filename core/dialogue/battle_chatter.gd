class_name BattleChatter
extends RefCounted
## Decide se o herói fala agora. Cada momento vale uma vez por luta, e nunca o mesmo duas vezes seguidas.

const NOTHING: int = -1

## O último que ele disse, para a próxima luta não repetir.
var last_moment: int

var _lines: BattleLines
var _config: ChatterConfig
var _rng: RandomNumberGenerator
var _left: int
var _asked: Array[BattleLines.Moment] = []


func _init(lines: BattleLines, config: ChatterConfig, is_boss: bool, last: int, rng: RandomNumberGenerator) -> void:
	_lines = lines
	_config = config
	_left = config.boss_limit if is_boss else config.common_limit
	last_moment = last
	_rng = rng


## Vazio: ele fica quieto.
func line_for(moment: BattleLines.Moment) -> String:
	if _left <= 0 or moment in _asked or moment == last_moment:
		return ""
	_asked.append(moment)
	if _rng.randf() >= _config.chances.get(moment, 0.0):
		return ""
	_left -= 1
	last_moment = moment
	return _lines.texts.get(moment, "")


func is_low(life: float, max_life: float) -> bool:
	return life <= max_life * _config.low_life
