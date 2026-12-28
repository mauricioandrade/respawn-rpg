class_name ShopUI
extends PixelCanvas
## Balcão do vendedor: lista de itens com preço, o que já tem na bolsa e quantas moedas sobram.

signal _closed

const BUY_SOUND: AudioStream = preload("res://assets/sons/batalha/moeda.wav")
const LEAVE: String = "Sair"
const ROW: int = 12
const GOLD_LIGHT := Color("ffe27a")
const MUTED := Color("b8bed8")
const DISABLED := Color("5a6592")

var _stock: Array[ItemData] = []
var _talk: ShopTalk
var _index: int = 0
var _labels: Array[Label] = []

@onready var _portrait: TextureRect = $Panel/Portrait
@onready var _name: Label = $Panel/SpeakerName
@onready var _coins: Label = $Panel/Coins
@onready var _speech: Label = $Panel/Speech
@onready var _details: Label = $Panel/Details
@onready var _list: Control = $Panel/List


func _ready() -> void:
	super()
	hide()


## Use com await: volta quando o jogador sai da loja.
func open(stock: Array[ItemData], speaker: SpeakerData, talk: ShopTalk) -> void:
	_stock = stock
	_talk = talk
	_speech.text = talk.line_for_visit(GameState.progress.shop_visits)
	GameState.progress.shop_visits += 1
	_portrait.texture = speaker.portrait
	_name.text = speaker.display_name
	_build_rows()
	_select(0)
	show()
	await _closed


func _unhandled_input(event: InputEvent) -> void:
	if not visible or event.is_echo():
		return
	if event.is_action_pressed("move_up"):
		_move_to(posmod(_index - 1, _labels.size()))
	elif event.is_action_pressed("move_down"):
		_move_to(posmod(_index + 1, _labels.size()))
	elif event.is_action_pressed("interact") or event.is_action_pressed("ui_accept"):
		_confirm()
	elif event.is_action_pressed("ui_cancel"):
		_close()
	else:
		return
	get_viewport().set_input_as_handled()


func _build_rows() -> void:
	for label: Label in _labels:
		label.queue_free()
	_labels.clear()
	for i: int in _stock.size() + 1:
		var label := Label.new()
		label.position = Vector2(0, i * ROW)
		label.size = Vector2(_list.size.x, ROW)
		label.mouse_filter = Control.MOUSE_FILTER_STOP
		label.mouse_entered.connect(_move_to.bind(i))
		label.gui_input.connect(_on_row_input.bind(i))
		_list.add_child(label)
		_labels.append(label)


func _move_to(index: int) -> void:
	if index != _index:
		MenuSounds.move()
	_select(index)


func _select(index: int) -> void:
	_index = index
	var progress: HeroProgress = GameState.progress
	_coins.text = "%d moedas" % progress.coins
	for i: int in _labels.size():
		var is_item: bool = i < _stock.size()
		var text: String = "%s  %d moedas" % [_stock[i].display_name, _stock[i].price] if is_item else LEAVE
		_labels[i].text = ("> " if i == index else "  ") + text
		var color: Color = GOLD_LIGHT if i == index else MUTED
		if is_item and not progress.can_buy(_stock[i]):
			color = DISABLED
		_labels[i].add_theme_color_override("font_color", color)
	if index < _stock.size():
		var item: ItemData = _stock[index]
		_details.text = "Cura %d%% da vida em batalha.\nNa bolsa: %d de %d" % [
			roundi(item.life_ratio * 100.0), progress.items.get(item, 0), item.max_carried
		]
	else:
		_details.text = "Volte sempre. Vivo, de preferência."


func _confirm() -> void:
	if _index == _stock.size():
		_close()
	else:
		if GameState.progress.can_buy(_stock[_index]):
			AudioBus.play(BUY_SOUND)
		else:
			MenuSounds.denied()
			_speech.text = _talk.full_bag if GameState.progress.is_full(_stock[_index]) else _talk.no_coins
		GameState.progress.buy(_stock[_index])
		_select(_index)


func _close() -> void:
	MenuSounds.back()
	hide()
	_closed.emit()


func _on_row_input(event: InputEvent, index: int) -> void:
	var button := event as InputEventMouseButton
	if button != null and button.pressed and button.button_index == MOUSE_BUTTON_LEFT:
		_select(index)
		_confirm()
