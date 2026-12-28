class_name ActiveDrink
extends RefCounted
## Uma dose no corpo do herói e quanto ela ainda dura.

var data: DrinkData
var turns_left: int
## Não conta na toxicidade.
var is_extra: bool


func _init(drink: DrinkData, is_extra_dose: bool = false) -> void:
	data = drink
	turns_left = drink.turns
	is_extra = is_extra_dose
