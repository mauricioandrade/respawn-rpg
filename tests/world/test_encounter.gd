extends GutTest
## Encontros do mapa: somem depois de vencidos, e fugir devolve o herói afastado.


func after_each() -> void:
	GameState.defeated.clear()


func _open(path: String) -> Room:
	var room: Room = (load(path) as PackedScene).instantiate()
	for area: Area3D in room.get_node("Encounters").get_children() + room.get_node("Exits").get_children():
		area.monitoring = false
	add_child_autofree(room)
	return room


func test_defeated_encounter_does_not_come_back() -> void:
	GameState.defeated.append(&"1d_lobo")
	var room := _open("res://scenes/world/room_1d.tscn")
	await wait_physics_frames(2)
	assert_null(room.get_node_or_null("Encounters/Wolf"))
	assert_not_null(room.get_node_or_null("Encounters/CrowAndSlime"))


func test_fleeing_moves_the_hero_away() -> void:
	var room := _open("res://scenes/world/room_1a.tscn")
	await wait_physics_frames(2)
	var request := BattleRequest.new([], "", Vector3(2.0, 0.0, 1.5))
	request.encounter_position = Vector3(3.5, 0.0, 1.5)
	room.resume_after_battle(request, Battle.Outcome.FLED)
	assert_almost_eq(room.hero.position.x, -0.5, 0.2)
	room.resume_after_battle(request, Battle.Outcome.VICTORY)
	assert_almost_eq(room.hero.position.x, 2.0, 0.01)


func test_there_is_room_to_avoid_every_encounter() -> void:
	for path: String in ["res://scenes/world/room_1a.tscn", "res://scenes/world/room_1d.tscn"]:
		var room := _open(path)
		await wait_physics_frames(2)
		for encounter: Encounter in room.get_node("Encounters").get_children():
			var has_way: bool = false
			for z: int in range(-3, 6):
				var spot := Vector3(encounter._origin.x, 0.0, z)
				var is_far: bool = absf(z - encounter._origin.z) > 2.0
				if is_far and not room.hero.test_move(Transform3D(Basis.IDENTITY, spot), Vector3.ZERO):
					has_way = true
			assert_true(has_way, encounter.name)


func test_encounter_ids_are_unique() -> void:
	var seen: Array[StringName] = []
	for path: String in ["res://scenes/world/room_1a.tscn", "res://scenes/world/room_1d.tscn"]:
		for encounter: Encounter in _open(path).get_node("Encounters").get_children():
			assert_false(encounter.id in seen, encounter.id)
			seen.append(encounter.id)
