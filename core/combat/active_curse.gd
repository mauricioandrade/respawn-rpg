class_name ActiveCurse
extends RefCounted
## Uma maldição em um inimigo e quanto ela ainda dura.

var data: CurseData
var turns_left: int


func _init(curse_data: CurseData) -> void:
	data = curse_data
	turns_left = curse_data.turns


func lasts_until_hit() -> bool:
	return data.turns == 0
