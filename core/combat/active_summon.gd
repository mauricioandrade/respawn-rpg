class_name ActiveSummon
extends RefCounted
## Um espírito em campo.

var data: SummonData
var turns_left: int


func _init(summon: SummonData) -> void:
	data = summon
	turns_left = summon.turns
