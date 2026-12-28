class_name KeepsakesUI
extends PixelCanvas
## As lembranças da Terra: qual o herói leva e como liberar as que faltam.

signal _closed

const UNKNOWN: String = "???"
const OWN_HINT: String = "Está em algum canto da escola."
const LOCKED_COLOR := Color(0, 0, 0, 0.55)

var _keepsakes: Array[KeepsakeData] = []
var _open: Array[KeepsakeData] = []

@onready var _icon: TextureRect = $Panel/Icon
@onready var _count: Label = $Panel/Count
@onready var _list: RowList = $Panel/List
@onready var _details: Label = $Panel/Details


func _ready() -> void:
	super()
	hide()
	_list.pointed.connect(_on_pointed)
	_list.chosen.connect(_on_chosen)
	_list.cancelled.connect(_close)


## Use com await: volta quando o jogador sai da tela.
func open() -> void:
	_keepsakes = GameState.CONFIG.keepsakes
	_open = GameState.open_keepsakes()
	_count.text = "%d de %d" % [_open.size(), _keepsakes.size()]
	show()
	_refresh(maxi(0, _keepsakes.find(GameState.progress.keepsake)))
	await _closed


func _refresh(index: int) -> void:
	var texts: Array[String] = []
	var enabled: Array[bool] = []
	for keepsake: KeepsakeData in _keepsakes:
		var is_open: bool = keepsake in _open
		var mark: String = "[x] " if keepsake == GameState.progress.keepsake else "[ ] "
		texts.append(mark + (keepsake.display_name if is_open else UNKNOWN))
		enabled.append(is_open)
	texts.append("Voltar")
	enabled.append(true)
	_list.show_rows(texts, enabled, index)


func _on_pointed(index: int) -> void:
	_icon.visible = index < _keepsakes.size()
	if not _icon.visible:
		_details.text = "Volta para a fogueira."
		return
	var keepsake: KeepsakeData = _keepsakes[index]
	var is_open: bool = keepsake in _open
	_icon.texture = keepsake.icon
	_icon.modulate = Color.WHITE if is_open else LOCKED_COLOR
	if is_open:
		var is_carried: bool = keepsake == GameState.progress.keepsake
		_details.text = "%s\n%s" % [
			GameState.progress.worn(keepsake).description, "Escolha de novo para deixar aqui." if is_carried else "Só dá para levar uma."
		]
	elif keepsake.owner == GameState.hero_or_default().id:
		_details.text = OWN_HINT
	else:
		_details.text = "Zere o jogo com %s para liberar." % GameState.hero_name(keepsake.owner)


func _on_chosen(index: int) -> void:
	if index >= _keepsakes.size():
		_close()
		return
	var chosen: KeepsakeData = _keepsakes[index]
	GameState.progress.carry(null if chosen == GameState.progress.keepsake else chosen)
	_refresh(index)


func _close() -> void:
	hide()
	_closed.emit()
