class_name SwappedRecordsUI
extends PixelCanvas
## As fichas dos outros heróis abertas na mesa, e a Fila dos Vencidos: qual enfrentar.

signal _picked(index: int)

const CLOSED: int = -1

const UNKNOWN_HINT: String = "Esta ficha não é sua. Quem está nela não sabe o seu nome. Não dá para fugir."
const BEATEN_HINT: String = "O nome já está riscado. Dá para lutar de novo."
const QUEUE_NAME: String = "Fila dos Vencidos"
const BACK_HINT: String = "Fecha as fichas."

var _records: Array[SwappedRecordData] = []
var _known: BestiaryRecord
var _queue_sheet: Texture2D
var _queue_hint: String

@onready var _portrait: CreaturePortrait = $Panel/Portrait
@onready var _count: Label = $Panel/Count
@onready var _name: Label = $Panel/Name
@onready var _list: RowList = $Panel/List
@onready var _details: Label = $Panel/Details


func _ready() -> void:
	super()
	hide()
	_list.pointed.connect(_on_pointed)
	_list.chosen.connect(_on_chosen)
	_list.cancelled.connect(_pick.bind(CLOSED))


## Use com await: volta com o número da ficha, com records.size() para a fila, ou com CLOSED.
func choose(records: Array[SwappedRecordData], queue_sheet: Texture2D, queue_hint: String, index: int = 0) -> int:
	_records = records
	_queue_sheet = queue_sheet
	_queue_hint = queue_hint
	_known = GameState.bestiary.read()
	var texts: Array[String] = []
	var enabled: Array[bool] = []
	var beaten: int = 0
	for record: SwappedRecordData in records:
		var is_beaten: bool = GameState.progress.is_cleared(record.id)
		beaten += int(is_beaten)
		texts.append("%s %s" % ["[x]" if is_beaten else "[ ]", GameState.hero_name(record.owner)])
		enabled.append(true)
	texts.append(QUEUE_NAME)
	texts.append("Voltar")
	enabled.append_array([true, true])
	_count.text = "%d de %d" % [beaten, records.size()]
	show()
	_list.show_rows(texts, enabled, index)
	return await _picked


func _on_pointed(index: int) -> void:
	var is_fight: bool = index <= _records.size()
	_portrait.visible = is_fight
	_name.visible = is_fight
	if not is_fight:
		_details.text = BACK_HINT
		return
	if index == _records.size():
		_name.text = QUEUE_NAME
		_portrait.show_creature(_queue_sheet, true)
		_details.text = _queue_hint
		return
	var record: SwappedRecordData = _records[index]
	_name.text = record.enemy.display_name if _known.has_met(record.enemy.id) else "???"
	_portrait.show_creature(record.enemy.battle_sheet, _known.has_defeated(record.enemy.id))
	_details.text = BEATEN_HINT if GameState.progress.is_cleared(record.id) else UNKNOWN_HINT


func _on_chosen(index: int) -> void:
	_pick(index if index <= _records.size() else CLOSED)


func _pick(index: int) -> void:
	hide()
	_picked.emit(index)
