class_name RecordTable
extends TalkSpot
## A mesa das nove fichas. Antes do Rei, rende uma conversa; depois dele, abre as Fichas Trocadas e a Fila dos Vencidos.

const START_SOUND: AudioStream = preload("res://assets/sons/mundo/encontro.wav")

@export var records: SwappedRecordList
## A luta que abre as fichas.
@export var opens_after: StringName
@export var open_action: String
## O narrador, na primeira visita à sala com as fichas abertas.
@export var greeting: DialogueData
@export var greeting_id: StringName
## Depois de vencer todas as que este herói pode abrir.
@export var farewell: DialogueData
@export var farewell_id: StringName
@export var screen: SwappedRecordsUI
@export var queue: QueueData
@export var queue_screen: QueueUI

## Trocável nos testes, para conferir o pedido sem mudar de cena.
var start_battle: Callable = SceneRouter.go_to_battle


func _ready() -> void:
	super()
	if not GameState.progress.is_cleared(opens_after):
		return
	point.action = open_action
	var room := owner as Room
	room.visited.connect(_say_once.bind(greeting, greeting_id))
	room.battle_ended.connect(_on_battle_ended)


func _on_used() -> void:
	if not GameState.progress.is_cleared(opens_after):
		await super()
		return
	await _say_once(greeting, greeting_id)
	_choose()


# Ganhando ou perdendo, ele volta à mesa com ela aberta na mesma ficha.
func _on_battle_ended(request: BattleRequest) -> void:
	if not request.is_challenge:
		return
	(owner as Room).hero.stop()
	await SceneRouter.settle()
	if request.run != null:
		_follow(request.run)
		return
	var all: Array[SwappedRecordData] = records.open_to(GameState.hero_or_default().id)
	if all.all(func(record: SwappedRecordData) -> bool: return GameState.progress.is_cleared(record.id)):
		await _say_once(farewell, farewell_id)
	_choose(all.find_custom(func(record: SwappedRecordData) -> bool: return record.id == request.encounter_id))


func _choose(index: int = 0) -> void:
	var room := owner as Room
	room.hero.stop()
	var hero_id: StringName = GameState.hero_or_default().id
	var open: Array[SwappedRecordData] = records.open_to(hero_id)
	var best: int = GameState.challenges.read().best_turns(hero_id)
	var hint: String = QueueUI.START_TEXT + ("\nO melhor: %d turnos." % best if best > 0 else "")
	var last_foe: EnemyData = queue.stages[-1].source_for(hero_id)
	var chosen: int = await screen.choose(open, last_foe.battle_sheet, hint, index)
	if chosen == SwappedRecordsUI.CLOSED:
		room.hero.resume()
		return
	if chosen == open.size():
		_follow(_new_run())
		return
	var record: SwappedRecordData = open[chosen]
	await _say_once(record.talk_for(hero_id), record.talk_mark())
	room.hero.stop()
	var request := _request_for(record.enemy_for(hero_id))
	request.encounter_id = record.id
	_start(request)


func _new_run() -> QueueRun:
	return QueueRun.new(queue, GameState.hero_or_default(), GameState.progress.snapshot(), GameState.CONFIG)


# Antes da primeira luta, entre uma e outra, e no fim.
func _follow(run: QueueRun) -> void:
	var room := owner as Room
	room.hero.stop()
	if not await queue_screen.ask(run, GameState.challenges.read().best_turns(GameState.hero_or_default().id)):
		# Quem terminou sai da mesa se continuar apertando, em vez de cair em outra fila.
		_choose(records.open_to(GameState.hero_or_default().id).size() + int(run.is_finished()))
		return
	if run.is_lost:
		run = _new_run()
	var request := _request_for(run.next_enemy())
	request.run = run
	_start(request)


func _request_for(foe: EnemyData) -> BattleRequest:
	var room := owner as Room
	var request := BattleRequest.new([foe], room.scene_file_path, room.hero.global_position)
	request.stage = room.battle_stage
	request.is_challenge = true
	return request


func _start(request: BattleRequest) -> void:
	AudioBus.play(START_SOUND, 0.0, false)
	start_battle.call(request)


func _say_once(talk: DialogueData, mark: StringName) -> void:
	if GameState.progress.is_cleared(mark):
		return
	await (owner as Room).talk(talk)
	GameState.progress.clear(mark)
	GameState.save()
