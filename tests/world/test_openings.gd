extends GutTest
## A conversa de chegada de uma sala não pode ter a marca de uma luta: ouvi-la contaria como vitória.


func test_openings_never_share_an_id_with_a_fight() -> void:
	var openings: Dictionary[StringName, String] = {}
	var fights: Array[StringName] = []
	for name: String in WorldRooms.HALF_SIZES:
		var room: Room = (load(WorldRooms.FOLDER + name + ".tscn") as PackedScene).instantiate()
		if room.opening != null:
			assert_ne(room.opening_id, &"", name)
			openings[room.opening_id] = name
		for node: Node in room.find_children("*", "", true, false):
			if node is Encounter:
				fights.append((node as Encounter).id)
		room.free()
	assert_gt(fights.size(), 0)
	for id: StringName in openings:
		assert_does_not_have(fights, id, openings[id])
