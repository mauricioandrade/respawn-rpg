class_name RegionOne
extends RefCounted
## As salas da região 1, para os testes que passam por todas.

const FOLDER: String = "res://scenes/world/"
## Metade da largura e da profundidade por onde o herói anda.
const HALF_SIZES: Dictionary[String, Vector2] = {
	"room_1a": Vector2(12, 6),
	"room_1b": Vector2(16, 6),
	"room_1c": Vector2(14, 8),
	"room_1d": Vector2(16, 7),
	"room_1e_binga": Vector2(12, 6),
	"room_1f": Vector2(8, 6),
	"room_1g": Vector2(18, 8),
	"room_1h": Vector2(12, 7),
}


## Todas, ou só a da variável de ambiente ROOM, para dividir os testes lentos em processos.
static func rooms() -> Array[String]:
	var only: String = OS.get_environment("ROOM")
	return [only] as Array[String] if only != "" else HALF_SIZES.keys()


static func path(room: String) -> String:
	return FOLDER + room + ".tscn"


## Sala parada: sem saídas nem encontros disparando sozinhos.
static func quiet(room: String) -> Room:
	var scene: Room = (load(path(room)) as PackedScene).instantiate()
	for area: Area3D in scene.get_node("Exits").get_children() + scene.get_node("Encounters").get_children():
		area.monitoring = false
	return scene
