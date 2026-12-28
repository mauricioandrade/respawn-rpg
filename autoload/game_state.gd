extends Node
## Campanha em andamento. Sem herói escolhido (sala aberta direto no editor), nada é salvo.

const SAVE_DIRECTORY: String = "user://saves"
const ENDINGS_FILE: String = "user://finais.json"
const ENDING_PATH: String = "res://data/endings/%s.tres"
const TRUE_ENDING: StringName = &"verdadeiro"
const ROOM_PATH: String = "res://scenes/world/%s.tscn"
const GOD_HALL: String = "res://scenes/prologue/god_hall.tscn"
const FIRST_SPAWN: StringName = &"Start"
const CONFIG: CampaignConfig = preload("res://data/campaign_config.tres")
const DEFAULT_HERO: HeroData = preload("res://data/heroes/binga.tres")

var hero: HeroData
var mode: ModeData
## Sempre existe: sem campanha, é um progresso novo do herói padrão.
var progress: HeroProgress
## Batalha que a cena de batalha deve abrir.
var battle: BattleRequest
var saves := SaveRepository.new(SAVE_DIRECTORY)
## Final que a cena de final deve mostrar.
var ending: EndingData
var endings := EndingRepository.new(ENDINGS_FILE)

# Última chegada a uma sala. É para onde se volta ao carregar ou ao perder.
var _room_id: StringName
var _spawn: StringName


func _init() -> void:
	reset()


func begin(chosen_hero: HeroData, chosen_mode: ModeData, saved: ProgressSnapshot = null) -> void:
	hero = chosen_hero
	mode = chosen_mode
	battle = null
	progress = HeroProgress.new(chosen_hero.battle, CONFIG)
	if saved != null:
		progress.restore(saved)


## Sai da campanha sem mexer no save.
func reset() -> void:
	begin(DEFAULT_HERO, null)
	hero = null


func hero_or_default() -> HeroData:
	return hero if hero != null else DEFAULT_HERO


## O final deste herói. Chamado antes de abrir a cena de final.
func choose_ending(ending_id: StringName) -> void:
	ending = load(ENDING_PATH % ("%s_%s" % [hero_or_default().id, ending_id]))


func choose_true_ending() -> void:
	ending = load(ENDING_PATH % TRUE_ENDING)


## Marca o final escolhido como visto e devolve o registro atualizado.
func record_ending() -> EndingRecord:
	var record: EndingRecord = endings.read()
	if ending.id == TRUE_ENDING:
		record.saw_true_ending = true
	else:
		record.add(hero_or_default().id, ending.id)
	var error: Error = endings.write(record)
	if error != OK:
		push_error("Não consegui salvar os finais: %s" % error_string(error))
	return record


func camp_heal_ratio() -> float:
	return mode.camp_heal_ratio if mode != null else 1.0


## Lê o save e confere também se a sala dele ainda existe.
func read_save(hero_id: StringName) -> SaveResult:
	var result: SaveResult = saves.read(hero_id)
	if result.status == SaveResult.Status.OK and not ResourceLoader.exists(room_path(result.data.room_id)):
		return SaveResult.new(SaveResult.Status.CORRUPT)
	return result


func room_path(room_id: StringName) -> String:
	return ROOM_PATH % room_id


func first_room_path() -> String:
	return room_path(hero_or_default().first_room)


func last_room_path() -> String:
	return room_path(_room_id)


func last_spawn() -> StringName:
	return _spawn


func record_arrival(path: String, spawn: StringName) -> void:
	_room_id = path.get_file().get_basename()
	_spawn = spawn
	save()


## Grava o progresso atual com a última chegada como lugar.
func save() -> void:
	if hero == null:
		return
	var error: Error = saves.write(SaveData.new(hero.id, mode.id, _room_id, _spawn, progress.snapshot()))
	if error != OK:
		push_error("Não consegui salvar a campanha de %s: %s" % [hero.display_name, error_string(error)])
