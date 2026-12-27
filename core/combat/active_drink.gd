class_name ActiveDrink
extends RefCounted
## Uma dose no corpo do herói e quanto ela ainda dura.

var data: DrinkData
var turns_left: int


func _init(drink: DrinkData) -> void:
	data = drink
	turns_left = drink.turns
