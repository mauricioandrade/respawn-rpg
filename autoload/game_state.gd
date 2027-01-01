extends Node
## Campanha em andamento. Sem herói escolhido (sala aberta direto no editor), nada é salvo.

signal achievement_unlocked(achievement: AchievementData)

const SAVE_DIRECTORY: String = "user://saves"
const ENDINGS_FILE: String = "user://finais.json"
const ACHIEVEMENTS_FILE: String = "user://conquistas.json"
const BESTIARY_FILE: String = "user://criaturas.json"
## Contagem de fugas, usada pelas conquistas.
const FLEES: StringName = &"fugas"
const ENDING_PATH: String = "res://data/endings/%s.tres"
const TRUE_ENDING: StringName = &"verdadeiro"
const HERO_PATH: String = "res://data/heroes/%s.tres"
const ENEMY_PATH: String = "res://data/enemies/%s.tres"
const ROOM_PATH: String = "res://scenes/world/%s.tscn"
const GOD_HALL: String = "res://scenes/prologue/god_hall.tscn"
## Marca de que o herói já achou a lembrança dele.
const KEEPSAKE_FOUND: StringName = &"2e_lembranca"
const FIRST_SPAWN: StringName = &"Start"
const CONFIG: CampaignConfig = preload("res://data/campaign_config.tres")
const ACHIEVEMENTS: AchievementList = preload("res://data/achievements/lista.tres")
const BESTIARY: Bestiary = preload("res://data/bestiary/livro.tres")
const CHALLENGES_FILE: String = "user://desafios.json"
## Filas terminadas, usadas pela conquista.
const QUEUES: StringName = &"filas"
const SWAPPED_RECORDS: SwappedRecordList = preload("res://data/challenges/fichas.tres")
const DEFAULT_HERO: HeroData = preload("res://data/heroes/binga.tres")

var hero: HeroData
var mode: ModeData
## Sempre existe: sem campanha, é um progresso novo do herói padrão.
var progress: HeroProgress
## Batalha que a cena de batalha deve abrir.
var battle: BattleRequest
## O momento em que o herói falou na última luta, para a próxima não repetir. Não vai para o save.
var last_battle_moment: int = BattleChatter.NOTHING
var saves := SaveRepository.new(SAVE_DIRECTORY)
## Final que a cena de final deve mostrar.
var ending: EndingData
var endings := EndingRepository.new(ENDINGS_FILE)
var achievements := AchievementRepository.new(ACHIEVEMENTS_FILE)
var challenges := ChallengeRepository.new(CHALLENGES_FILE)
var bestiary := BestiaryRepository.new(BESTIARY_FILE)

# Última chegada a uma sala. É para onde se volta ao carregar ou ao perder.
var _room_id: StringName
var _spawn: StringName


func _init() -> void:
	reset()


func begin(chosen_hero: HeroData, chosen_mode: ModeData, saved: ProgressSnapshot = null) -> void:
	hero = chosen_hero
	mode = chosen_mode
	battle = null
	last_battle_moment = BattleChatter.NOTHING
	progress = HeroProgress.new(chosen_hero.battle, CONFIG)
	if saved != null:
		progress.restore(saved)


## Sai da campanha sem mexer no save.
func reset() -> void:
	begin(DEFAULT_HERO, null)
	hero = null


func hero_or_default() -> HeroData:
	return hero if hero != null else DEFAULT_HERO


func hero_name(hero_id: StringName) -> String:
	return (load(HERO_PATH % hero_id) as HeroData).display_name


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
	var facts := achievement_facts()
	facts.finished_mode = mode.id if mode != null and ending.id != TRUE_ENDING else &""
	_unlock_achievements(facts)
	return record


func achievement_facts() -> AchievementFacts:
	var facts := AchievementFacts.new(endings.read(), achievements.read(), CONFIG.heroes_to_finish)
	if hero != null:
		facts.cleared = progress.snapshot().cleared
	return facts


## Confere o que já dá para saber sem luta: o que o herói venceu e os finais vistos.
func refresh_achievements() -> void:
	_unlock_achievements(achievement_facts())


## O livro com tudo o que os saves e os finais já contam, mesmo os de antes de ele existir.
func open_bestiary() -> BestiaryRecord:
	var record: BestiaryRecord = bestiary.read()
	var finished: EndingRecord = endings.read()
	var has_new: bool = false
	for hero_id: StringName in CONFIG.heroes_to_finish:
		var result: SaveResult = saves.read(hero_id)
		if result.status == SaveResult.Status.OK and result.data.progress != null:
			has_new = BESTIARY.fill_from(record, hero_id, result.data.progress.cleared) or has_new
			for enemy: StringName in SWAPPED_RECORDS.beaten_in(result.data.progress.cleared):
				if not record.has_defeated(enemy):
					record.defeat(enemy)
					has_new = true
		if finished.has_finished(hero_id):
			has_new = BESTIARY.fill_from(record, hero_id, BESTIARY.finished_encounters) or has_new
	if has_new:
		_save_bestiary(record)
	return record


func _save_bestiary(record: BestiaryRecord) -> void:
	var error: Error = bestiary.write(record)
	if error != OK:
		push_error("Não consegui salvar o livro de criaturas: %s" % error_string(error))


func enemy_by_id(enemy_id: StringName) -> EnemyData:
	return load(ENEMY_PATH % enemy_id)


## Confere as conquistas e o livro de criaturas depois de uma luta.
func judge_battle(report: BattleReport) -> void:
	if hero == null:
		return
	var facts := achievement_facts()
	facts.battle = report
	if report.outcome == Battle.Outcome.FLED:
		facts.record.add_to(FLEES)
	_unlock_achievements(facts)
	var record: BestiaryRecord = bestiary.read()
	record.add_battle(report)
	_save_bestiary(record)


func _unlock_achievements(facts: AchievementFacts) -> void:
	var earned: Array[AchievementData] = ACHIEVEMENTS.unlock_met(facts)
	if earned.is_empty() and facts.battle == null:
		return
	var error: Error = achievements.write(facts.record)
	if error != OK:
		push_error("Não consegui salvar as conquistas: %s" % error_string(error))
	for achievement: AchievementData in earned:
		achievement_unlocked.emit(achievement)


## Guarda o total de turnos de quem terminou a Fila dos Vencidos, se for o melhor dele.
func finish_queue(turns: int) -> void:
	if hero == null:
		return
	var record: ChallengeRecord = challenges.read()
	record.add(hero.id, turns)
	var error: Error = challenges.write(record)
	if error != OK:
		push_error("Não consegui salvar os desafios: %s" % error_string(error))
	var facts := achievement_facts()
	facts.record.add_to(QUEUES)
	_unlock_achievements(facts)


func camp_heal_ratio() -> float:
	return mode.camp_heal_ratio if mode != null else 1.0


## As lembranças que ele pode levar: a própria, depois de achada, e a de cada herói que já zerou.
func open_keepsakes() -> Array[KeepsakeData]:
	var record: EndingRecord = endings.read()
	var is_found: bool = progress.is_cleared(KEEPSAKE_FOUND)
	return CONFIG.keepsakes.filter(func(keepsake: KeepsakeData) -> bool:
		return is_found if keepsake.owner == hero_or_default().id else record.has_finished(keepsake.owner)
	)


func own_keepsake() -> KeepsakeData:
	for keepsake: KeepsakeData in CONFIG.keepsakes:
		if keepsake.owner == hero_or_default().id:
			return keepsake
	return null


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
	# Quem já tinha avançado antes de existirem conquistas ganha ao entrar em uma sala.
	if hero != null:
		refresh_achievements()


## Grava o progresso atual com a última chegada como lugar.
func save() -> void:
	if hero == null:
		return
	var error: Error = saves.write(SaveData.new(hero.id, mode.id, _room_id, _spawn, progress.snapshot()))
	if error != OK:
		push_error("Não consegui salvar a campanha de %s: %s" % [hero.display_name, error_string(error)])
