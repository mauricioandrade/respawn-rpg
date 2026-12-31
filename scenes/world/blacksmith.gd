class_name Blacksmith
extends Npc
## O Téo na bigorna. Sozinho, ele trabalha. Quando o herói chega perto, mostra a palma acesa e espera.
## A conversa abre a forja. Na primeira vez, antes os dois se conhecem.

const HAMMER_SOUND: AudioStream = preload("res://assets/sons/mundo/martelo.wav")
const BREATH: Array[int] = [0, 1]
const BLINK: int = 2
const RAISED: int = 3
const STRUCK: int = 4
const PALM: int = 5
const BREATH_SECONDS: float = 0.6
const BLINK_EVERY: float = 4.0
const BLINK_SECONDS: float = 0.15
const GREETING_SECONDS: float = 1.2
## Bate três vezes e descansa até a rodada seguinte.
const ROUND_SECONDS: float = 7.0
const BLOWS: int = 3
const BLOW_SECONDS: float = 0.7
## Parte da batida com o martelo no alto.
const RAISED_RATIO: float = 0.6
## Marca no progresso que os dois já se conhecem, em qualquer fogueira.
const MET: StringName = &"teo_encontro"

@export var point: ExaminePoint
## Distância em que ele percebe o herói.
@export var notice_radius: float = 4.0
@export var meeting: DialogueData
## O que ele diz ao abrir a forja, uma por vez, em ordem.
@export var chats: Array[DialogueData] = []
@export var talk: SmithTalk
## Nesta fogueira ele também tempera e troca o caminho.
@export var can_rework: bool = false

var _is_greeting: bool = false
var _next_chat: int = 0

@onready var _hammer: AudioStreamPlayer3D = $Hammer
@onready var _forge_ui: ForgeUI = $ForgeUI


func _ready() -> void:
	super()
	_hammer.stream = HAMMER_SOUND
	point.used.connect(_on_used)


func _process(delta: float) -> void:
	var is_near: bool = sees_hero(notice_radius)
	if is_near != _is_greeting:
		_is_greeting = is_near
		_time = 0.0
	_time += delta
	var pose: int = _pose()
	if pose == STRUCK and _sprite.frame != STRUCK:
		_hammer.play()
	_sprite.frame = pose


func _pose() -> int:
	if _is_greeting and _time < GREETING_SECONDS:
		return PALM
	var in_round: float = fmod(_time, ROUND_SECONDS)
	if not _is_greeting and in_round < BLOWS * BLOW_SECONDS:
		return RAISED if fmod(in_round, BLOW_SECONDS) < BLOW_SECONDS * RAISED_RATIO else STRUCK
	if fmod(_time, BLINK_EVERY) > BLINK_EVERY - BLINK_SECONDS:
		return BLINK
	return BREATH[int(_time / BREATH_SECONDS) % 2]


func _on_used() -> void:
	var room := owner as Room
	if not GameState.progress.is_cleared(MET):
		await room.talk(meeting)
		GameState.progress.clear(MET)
	var chat: DialogueData = chats[_next_chat % chats.size()]
	_next_chat += 1
	var line: DialogueLine = chat.lines[0]
	room.hero.stop()
	var status: MapStatus = room.get_node("MapStatus")
	status.hide()
	await _forge_ui.open(talk, line.speaker, line.text_for(GameState.hero_or_default().id), can_rework)
	# A arma nova já aparece na mão dele.
	room.hero.dress(room.hero.wears_earth_clothes)
	room.refresh_status()
	status.show()
	room.hero.resume()
	GameState.save()
