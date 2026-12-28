class_name CratesGate
extends RouteGate
## Caixas jogadas embaixo de uma janela alta. Arrumadas, viram uma escada.

const LAND_SOUND: AudioStream = preload("res://assets/sons/batalha/baque.tres")
const HOP: float = 0.7
const HOP_SECONDS: float = 0.17


## Cada caixa vai para o Marker3D de mesmo nome dentro de Tidy.
func _play_opening() -> void:
	var tween: Tween = create_tween().set_trans(Tween.TRANS_SINE)
	for crate: Node3D in $Crates.get_children():
		var place: Vector3 = _tidy_place(crate).position
		tween.tween_property(crate, "position", crate.position + Vector3.UP * HOP, HOP_SECONDS)
		tween.tween_property(crate, "position", place + Vector3.UP * HOP, HOP_SECONDS)
		tween.parallel().tween_property(crate, "rotation", Vector3.ZERO, HOP_SECONDS)
		tween.tween_property(crate, "position", place, HOP_SECONDS)
		tween.tween_callback(AudioBus.play.bind(LAND_SOUND))
	await tween.finished


func _show_open() -> void:
	for crate: Node3D in $Crates.get_children():
		crate.position = _tidy_place(crate).position
		crate.rotation = Vector3.ZERO


func _tidy_place(crate: Node3D) -> Node3D:
	return $Tidy.get_node(NodePath(crate.name))
