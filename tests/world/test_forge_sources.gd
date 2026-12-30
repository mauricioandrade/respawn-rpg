extends GutTest
## Todo material sai de uma luta que existe, e o caminho de qualquer herói dá para as três forjas.

## Salas de rota: cada herói passa por uma por região, e pode pular.
const ROUTES: Array[String] = ["room_1e", "room_2h", "room_2i", "room_2j", "room_3h", "room_3i", "room_3j"]
## Os chefes de cada herói e os das duas últimas regiões não deixam nada.
const LAST_REGION_WITH_COMMON: int = 3

var _forge: ForgeConfig = (load("res://data/campaign_config.tres") as CampaignConfig).forge
# Luta -> sala.
var _rooms: Dictionary[StringName, String] = {}


func before_all() -> void:
	for name: String in WorldRooms.HALF_SIZES:
		var room: Node = (load(WorldRooms.FOLDER + name + ".tscn") as PackedScene).instantiate()
		for encounter: Node in room.find_children("*", "", true, false):
			if encounter is Encounter:
				_rooms[(encounter as Encounter).id] = name
		room.free()


func test_every_source_is_a_real_fight_of_one_material() -> void:
	var seen: Array[StringName] = []
	for material: MaterialData in _forge.materials:
		assert_false(material.sources.is_empty(), material.id)
		for id: StringName in material.sources:
			assert_true(_rooms.has(id), "%s de %s" % [id, material.id])
			assert_false(id in seen, "%s em dois materiais" % id)
			seen.append(id)


func test_every_fight_of_the_first_regions_drops_something() -> void:
	for id: StringName in _rooms:
		if String(id).left(1).to_int() <= LAST_REGION_WITH_COMMON:
			assert_eq(_forge.dropped_by(id).size(), 1, id)


func test_common_path_pays_each_forge_with_one_to_spare() -> void:
	for step: ForgeStepData in _forge.steps:
		var on_the_way: Array[StringName] = step.material.sources.filter(
			func(id: StringName) -> bool: return not ROUTES.any(func(route: String) -> bool: return _rooms[id].begins_with(route))
		)
		assert_gt(on_the_way.size(), step.amount, step.material.id)
