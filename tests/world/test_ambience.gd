extends GutTest
## O fundo de cada região: a sala e a luta que começa nela mostram o mesmo céu.

const BACKDROPS: String = "res://scenes/world/backdrops/%s.tscn"
const OUTSIDE_SCHOOL: Array[String] = ["2a", "2b"]


func test_rooms_and_their_battles_share_the_backdrop() -> void:
	for path: String in _rooms():
		var id: String = path.get_file().trim_prefix("room_").left(2)
		if id[0] not in ["1", "2", "3"]:
			continue
		var room: Room = autofree((load(path) as PackedScene).instantiate())
		var expected: String = BACKDROPS % _look_of(id)
		assert_eq(_backdrop_of(room), expected, path)
		var stage: Node = autofree((load(room.battle_stage) as PackedScene).instantiate())
		if not room.find_children("*", "Encounter", true, false).is_empty():
			assert_eq(_backdrop_of(stage), expected, "luta de %s" % path)


func test_closed_rooms_have_a_ceiling() -> void:
	for path: String in _rooms():
		var id: String = path.get_file().trim_prefix("room_").left(2)
		if id == "3h" or (id[0] == "2" and id not in OUTSIDE_SCHOOL):
			var room: Node = autofree((load(path) as PackedScene).instantiate())
			assert_not_null(room.get_node_or_null("Props/DarkCeiling"), path)


func test_ambience_adds_its_backdrop() -> void:
	for look: String in ["entardecer", "mata", "vila", "escola", "deserto", "torre"]:
		var ambience: Ambience = (load("res://scenes/world/ambience.tscn") as PackedScene).instantiate()
		ambience.backdrop = load(BACKDROPS % look)
		add_child_autofree(ambience)
		assert_eq(ambience.find_children("*", "WorldEnvironment", true, false).size(), 1, look)


func _look_of(id: String) -> String:
	match id[0]:
		"1":
			return "mata"
		"2":
			return "vila" if id in OUTSIDE_SCHOOL else "escola"
	return "deserto"


func _backdrop_of(scene: Node) -> String:
	return (scene.get_node("Ambience") as Ambience).backdrop.resource_path


func _rooms() -> Array[String]:
	var found: Array[String] = []
	for file: String in DirAccess.get_files_at("res://scenes/world"):
		if file.begins_with("room_") and file.ends_with(".tscn"):
			found.append("res://scenes/world/" + file)
	return found


func test_the_tower_entrance_is_at_dusk() -> void:
	var room: Node = autofree((load("res://scenes/world/room_4a.tscn") as PackedScene).instantiate())
	assert_eq(_backdrop_of(room), BACKDROPS % "torre")
