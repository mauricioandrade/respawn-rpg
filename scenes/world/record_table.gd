class_name RecordTable
extends TalkSpot
## A mesa das nove fichas. Antes do Rei, rende uma conversa; depois dele, abre as lutas contra os generais dos outros heróis.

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
	var all: Array[SwappedRecordData] = records.open_to(GameState.hero_or_default().id)
	if all.all(func(record: SwappedRecordData) -> bool: return GameState.progress.is_cleared(record.id)):
		await _say_once(farewell, farewell_id)
	_choose(all.find_custom(func(record: SwappedRecordData) -> bool: return record.id == request.encounter_id))


func _choose(index: int = 0) -> void:
	var room := owner as Room
	room.hero.stop()
	var record: SwappedRecordData = await screen.choose(records.open_to(GameState.hero_or_default().id), index)
	if record == null:
		room.hero.resume()
		return
	var hero_id: StringName = GameState.hero_or_default().id
	await _say_once(record.talk_for(hero_id), record.talk_mark())
	room.hero.stop()
	var request := BattleRequest.new([record.enemy_for(hero_id)], room.scene_file_path, room.hero.global_position)
	request.encounter_id = record.id
	request.stage = room.battle_stage
	request.is_challenge = true
	AudioBus.play(START_SOUND, 0.0, false)
	start_battle.call(request)


func _say_once(talk: DialogueData, mark: StringName) -> void:
	if GameState.progress.is_cleared(mark):
		return
	await (owner as Room).talk(talk)
	GameState.progress.clear(mark)
	GameState.save()
