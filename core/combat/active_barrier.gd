class_name ActiveBarrier
extends RefCounted
## A barreira em volta do herói e quanto ela ainda dura.

var data: BarrierData
var turns_left: int


func _init(barrier: BarrierData) -> void:
	data = barrier
	turns_left = barrier.turns
