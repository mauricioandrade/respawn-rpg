extends Node
## Campanha em andamento. Sem herói escolhido (sala aberta direto no editor), nada é salvo.

const SAVE_DIRECTORY: String = "user://saves"
const ROOM_PATH: String = "res://scenes/world/%s.tscn"
const FIRST_ROOM: StringName = &"room_1a"
const FIRST_SPAWN: StringName = &"Start"

var hero: HeroData
var mode: ModeData
## Batalha que a cena de batalha deve abrir.
var battle: BattleRequest
## Encontros já vencidos. Voltam ao recarregar a campanha.
var defeated: Array[StringName] = []
var saves := SaveRepository.new(SAVE_DIRECTORY)


func begin(chosen_hero: HeroData, chosen_mode: ModeData) -> void:
	hero = chosen_hero
	mode = chosen_mode
	defeated.clear()


## Lê o save e confere também se a sala dele ainda existe.
func read_save(hero_id: StringName) -> SaveResult:
	var result: SaveResult = saves.read(hero_id)
	if result.status == SaveResult.Status.OK and not ResourceLoader.exists(room_path(result.data.room_id)):
		return SaveResult.new(SaveResult.Status.CORRUPT)
	return result


func room_path(room_id: StringName) -> String:
	return ROOM_PATH % room_id


func record_arrival(path: String, spawn: StringName) -> void:
	if hero == null:
		return
	var room_id: StringName = path.get_file().get_basename()
	var error: Error = saves.write(SaveData.new(hero.id, mode.id, room_id, spawn))
	if error != OK:
		push_error("Não consegui salvar a campanha de %s: %s" % [hero.display_name, error_string(error)])
