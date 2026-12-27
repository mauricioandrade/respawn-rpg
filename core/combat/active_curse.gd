class_name ActiveCurse
extends RefCounted
## Uma maldição em um inimigo e quanto ela ainda dura.

var data: CurseData
var turns_left: int
## Quanto o enfraquecimento conta. 2: vale como se fossem duas.
var strength: float


func _init(curse_data: CurseData, curse_strength: float = 1.0) -> void:
	data = curse_data
	turns_left = curse_data.turns
	strength = curse_strength


func lasts_until_hit() -> bool:
	return data.turns == 0
