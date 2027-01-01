class_name SwappedRecordsUI
extends PixelCanvas
## As fichas dos outros heróis abertas na mesa: qual enfrentar.

signal _picked(record: SwappedRecordData)

const UNKNOWN_HINT: String = "Esta ficha não é sua. Quem está nela não sabe o seu nome. Não dá para fugir."
const BEATEN_HINT: String = "O nome já está riscado. Dá para lutar de novo."
const BACK_HINT: String = "Fecha as fichas."

var _records: Array[SwappedRecordData] = []
var _known: BestiaryRecord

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
	_list.cancelled.connect(_pick.bind(null))


## Use com await: volta com a ficha escolhida, ou null se ele fechou.
func choose(records: Array[SwappedRecordData], index: int = 0) -> SwappedRecordData:
	_records = records
	_known = GameState.bestiary.read()
	var texts: Array[String] = []
	var enabled: Array[bool] = []
	var beaten: int = 0
	for record: SwappedRecordData in records:
		var is_beaten: bool = GameState.progress.is_cleared(record.id)
		beaten += int(is_beaten)
		texts.append("%s %s" % ["[x]" if is_beaten else "[ ]", GameState.hero_name(record.owner)])
		enabled.append(true)
	texts.append("Voltar")
	enabled.append(true)
	_count.text = "%d de %d" % [beaten, records.size()]
	show()
	_list.show_rows(texts, enabled, index)
	return await _picked


func _on_pointed(index: int) -> void:
	var is_record: bool = index < _records.size()
	_portrait.visible = is_record
	_name.visible = is_record
	if not is_record:
		_details.text = BACK_HINT
		return
	var record: SwappedRecordData = _records[index]
	_name.text = record.enemy.display_name if _known.has_met(record.enemy.id) else "???"
	_portrait.show_creature(record.enemy.battle_sheet, _known.has_defeated(record.enemy.id))
	_details.text = BEATEN_HINT if GameState.progress.is_cleared(record.id) else UNKNOWN_HINT


func _on_chosen(index: int) -> void:
	_pick(_records[index] if index < _records.size() else null)


func _pick(record: SwappedRecordData) -> void:
	hide()
	_picked.emit(record)
