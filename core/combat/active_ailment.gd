class_name ActiveAilment
extends RefCounted
## Um mal no herói e quanto ainda dura.

var data: AilmentData
var turns_left: int


func _init(ailment: AilmentData) -> void:
	data = ailment
	turns_left = ailment.turns
