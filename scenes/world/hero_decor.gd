class_name HeroDecor
extends Node3D
## Decoração que muda com quem está jogando. Cada filho tem o id de um herói, e só o dele fica.


func _ready() -> void:
	for part: Node in get_children():
		if part.name != String(GameState.hero_or_default().id):
			part.queue_free()
