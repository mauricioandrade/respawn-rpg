class_name WorldRooms
extends RefCounted
## As salas prontas do mapa, para os testes que passam por todas.

const FOLDER: String = "res://scenes/world/"
## Metade da largura e da profundidade por onde o herói anda.
const HALF_SIZES: Dictionary[String, Vector2] = {
	"room_1a": Vector2(12, 6),
	"room_1a_anderson": Vector2(12, 6),
	"room_1a_daniel": Vector2(12, 6),
	"room_1a_dodo": Vector2(12, 6),
	"room_1a_gustavo": Vector2(12, 6),
	"room_1a_mauricio": Vector2(12, 6),
	"room_1a_pedro": Vector2(12, 6),
	"room_1a_rael": Vector2(12, 6),
	"room_1a_serginho": Vector2(12, 6),
	"room_1b": Vector2(16, 6),
	"room_1c": Vector2(14, 8),
	"room_1d": Vector2(16, 7),
	"room_1e_anderson": Vector2(12, 6),
	"room_1e_binga": Vector2(12, 6),
	"room_1e_daniel": Vector2(12, 6),
	"room_1e_dodo": Vector2(12, 6),
	"room_1e_gustavo": Vector2(12, 6),
	"room_1e_mauricio": Vector2(12, 6),
	"room_1e_pedro": Vector2(12, 6),
	"room_1e_rael": Vector2(12, 6),
	"room_1e_serginho": Vector2(12, 6),
	"room_1f": Vector2(8, 6),
	"room_1g": Vector2(18, 8),
	"room_1h": Vector2(12, 7),
	"room_1i": Vector2(12, 6),
	"room_2a": Vector2(16, 6),
	"room_2b": Vector2(14, 8),
	"room_2c": Vector2(18, 6),
	"room_2d": Vector2(13, 7),
	"room_2e": Vector2(8, 6),
	"room_2f": Vector2(16, 7),
	"room_2g": Vector2(12, 7),
	"room_2h": Vector2(12, 7),
	"room_2i": Vector2(12, 7),
	"room_2j": Vector2(12, 7),
	"room_3a": Vector2(16, 6),
	"room_3b": Vector2(14, 8),
	"room_3c": Vector2(18, 6),
	"room_3d": Vector2(13, 7),
	"room_3e": Vector2(8, 6),
	"room_3f": Vector2(16, 7),
	"room_3g": Vector2(12, 7),
	"room_3h": Vector2(12, 7),
	"room_3i": Vector2(12, 7),
	"room_3j": Vector2(12, 7),
	"room_4a": Vector2(16, 6),
	"room_4b": Vector2(14, 8),
	"room_4c": Vector2(18, 6),
	"room_4d": Vector2(13, 7),
	"room_4e": Vector2(8, 6),
	"room_4f": Vector2(16, 7),
	"room_4g": Vector2(12, 7),
	"room_4h": Vector2(12, 7),
	"room_4i": Vector2(12, 7),
	"room_4j": Vector2(12, 7),
	"room_5a": Vector2(18, 6),
	"room_5b": Vector2(12, 7),
	"room_5c": Vector2(12, 7),
	"room_5d": Vector2(12, 7),
	"room_5e": Vector2(18, 6),
	"room_5f": Vector2(8, 6),
	"room_5g": Vector2(18, 7),
	"room_5h": Vector2(14, 7),
	"room_5i": Vector2(12, 7),
	"room_5j": Vector2(14, 7),
}
## Salas de rota divididas por três heróis.
const SHARED: Dictionary[String, Array] = {
	"room_2h": [&"dodo", &"mauricio", &"daniel"],
	"room_2i": [&"binga", &"anderson", &"rael"],
	"room_2j": [&"pedro", &"serginho", &"gustavo"],
	"room_3h": [&"dodo", &"anderson", &"pedro"],
	"room_3i": [&"binga", &"gustavo", &"rael"],
	"room_3j": [&"daniel", &"serginho", &"mauricio"],
	"room_4h": [&"binga", &"gustavo", &"anderson"],
	"room_4i": [&"dodo", &"serginho", &"rael"],
	"room_4j": [&"daniel", &"mauricio", &"pedro"],
	"room_5b": [&"dodo", &"serginho", &"pedro"],
	"room_5c": [&"binga", &"rael", &"anderson"],
	"room_5d": [&"daniel", &"gustavo", &"mauricio"],
}

const HEROES: Array[StringName] = [&"binga", &"dodo", &"daniel", &"gustavo", &"serginho", &"rael", &"mauricio", &"anderson", &"pedro"]


## Quem entra na sala: só os donos, se ela é exclusiva. A 1A sem nome é a do Binga.
static func visitors(room: String) -> Array[StringName]:
	var owners: Array[StringName] = HEROES.filter(func(hero: StringName) -> bool: return room.ends_with(hero))
	if room == "room_1a":
		owners = [&"binga"]
	owners.assign(SHARED.get(room, owners))
	return owners if not owners.is_empty() else HEROES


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
