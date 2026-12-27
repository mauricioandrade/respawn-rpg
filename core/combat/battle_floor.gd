class_name BattleFloor
extends RefCounted
## Estado do chão durante a batalha. O fogo só pega onde há óleo.

var state: FloorData.State = FloorData.State.CLEAN
## Turnos de fogo que faltam.
var turns_left: int = 0

var _burn_turns: int


func _init(burn_turns: int) -> void:
	_burn_turns = burn_turns


func is_burning() -> bool:
	return state == FloorData.State.FIRE


func has_oil() -> bool:
	return state == FloorData.State.OIL


## Devolve true se algo mudou.
func apply(effect: FloorData.Effect) -> bool:
	match effect:
		FloorData.Effect.SPILL:
			if state != FloorData.State.CLEAN:
				return false
			state = FloorData.State.OIL
			return true
		FloorData.Effect.LIGHT:
			if not has_oil():
				return false
			state = FloorData.State.FIRE
			turns_left = _burn_turns
			return true
		FloorData.Effect.DOUSE:
			if not is_burning():
				return false
			_clean()
			return true
	return false


## Fim do turno, depois de queimar.
func age() -> void:
	turns_left -= 1
	if turns_left <= 0:
		_clean()


func _clean() -> void:
	state = FloorData.State.CLEAN
	turns_left = 0
