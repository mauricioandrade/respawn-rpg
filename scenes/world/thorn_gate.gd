class_name ThornGate
extends RouteGate
## Espinheiro: pega fogo e vira passagem.

const BURN_SOUND: AudioStream = preload("res://assets/sons/batalha/fogo.wav")
const FLAME: PackedScene = preload("res://scenes/world/flame.tscn")
const FLAME_PLACES: Array[Vector3] = [Vector3(-0.9, 0, 0.5), Vector3(0.1, 0, 0.6), Vector3(0.9, 0, 0.5)]
const CATCH_SECONDS: float = 0.5
const BURN_SECONDS: float = 1.5


func _play_opening() -> void:
	var tween: Tween = create_tween().set_parallel()
	var flames: Array[Flame] = []
	for place: Vector3 in FLAME_PLACES:
		var flame: Flame = FLAME.instantiate()
		add_child(flame)
		flame.position = place
		flame.scale = Vector3.ONE * 0.05
		flames.append(flame)
		tween.tween_callback(AudioBus.play.bind(BURN_SOUND)).set_delay(0.25 * flames.size())
		tween.tween_property(flame, "scale", Vector3.ONE * 1.1, CATCH_SECONDS).set_delay(0.25 * flames.size())
	for plant: Node3D in _plants():
		tween.tween_property(plant, "scale", Vector3.ONE * 0.01, BURN_SECONDS).set_delay(CATCH_SECONDS)
	await tween.finished
	_show_open()
	var fade: Tween = create_tween().set_parallel()
	for flame: Flame in flames:
		fade.tween_property(flame, "scale", Vector3.ONE * 0.05, CATCH_SECONDS)
	await fade.finished
	for flame: Flame in flames:
		flame.queue_free()


func _show_open() -> void:
	for plant: Node3D in _plants():
		plant.hide()


func _plants() -> Array[Node]:
	return get_children().filter(
		func(node: Node) -> bool: return node.name.begins_with("Stem") or node.name == "Leaves"
	)
