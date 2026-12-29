class_name ShopUI
extends PixelCanvas
## O casaco aberto do vendedor: o que ele tem, o preço e o que cada coisa faz.

signal _closed

const BUY_SOUND: AudioStream = preload("res://assets/sons/mundo/compra.wav")
const EAT_SOUND: AudioStream = preload("res://assets/sons/mundo/marmita.wav")
const STITCH_SOUND: AudioStream = preload("res://assets/sons/mundo/costura.wav")
const STITCH_ICON: Texture2D = preload("res://assets/loja/costura.png")
const LEAVE: String = "Sair"
const ROW: int = 12
const GOLD_LIGHT := Color("ffe27a")
const MUTED := Color("b8bed8")
const DISABLED := Color("5a6592")


## Uma linha da lista. O estado dela muda a cada compra, então tudo é perguntado na hora.
class Offer:
	var title: String
	var icon: Texture2D
	var price: int
	var details: String
	## Vazio: ainda está à venda.
	var sold_text: String = ""
	var can_buy: bool = false
	var is_bag_full: bool = false
	var buy: Callable
	var is_stitch: bool = false
	var sound: AudioStream = BUY_SOUND


var _stock: ShopStock
var _talk: ShopTalk
var _offers: Array[Offer] = []
var _index: int = 0
var _purchases: int = 0
var _labels: Array[Label] = []
var _prices: Array[Label] = []

@onready var _portrait: TextureRect = $Panel/Portrait
@onready var _icon: TextureRect = $Panel/Icon
@onready var _name: Label = $Panel/SpeakerName
@onready var _coins: Label = $Panel/Coins
@onready var _speech: Label = $Panel/Speech
@onready var _details: Label = $Panel/Details
@onready var _list: Control = $Panel/List


func _ready() -> void:
	super()
	hide()


## Use com await: volta quando o jogador sai da loja.
func open(stock: ShopStock, speaker: SpeakerData, talk: ShopTalk) -> void:
	_stock = stock
	_talk = talk
	_purchases = 0
	_portrait.texture = speaker.portrait
	_name.text = speaker.display_name
	var hero: HeroData = GameState.hero_or_default()
	_speech.text = talk.line_for_visit(GameState.progress.shop_visits, hero.id, hero.display_name)
	GameState.progress.shop_visits += 1
	_offers = _current_offers()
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


func _current_offers() -> Array[Offer]:
	var offers: Array[Offer] = []
	for item: ItemData in _stock.items:
		offers.append(_offer_item(item))
	for meal: MealData in _stock.meals:
		offers.append(_offer_meal(meal))
	for piece: GearData in _stock.gear:
		offers.append(_offer_gear(piece))
	if _stock.stitches and GameState.progress.keepsake != null:
		offers.append(_offer_stitch())
	return offers


func _offer_item(item: ItemData) -> Offer:
	var progress: HeroProgress = GameState.progress
	var offer := Offer.new()
	offer.title = item.display_name
	offer.icon = item.icon
	offer.price = item.price
	offer.can_buy = progress.can_buy(item)
	offer.is_bag_full = progress.is_full(item)
	offer.buy = progress.buy.bind(item)
	offer.details = "%s\nUsa na luta. Tem %d de %d. Bolsa: %d de %d." % [
		item.describe(progress.stats.item_life_bonus()), progress.items.get(item, 0), item.max_carried,
		progress.carried_items(), progress.bag_slots()
	]
	return offer


func _offer_meal(meal: MealData) -> Offer:
	var progress: HeroProgress = GameState.progress
	var offer := Offer.new()
	offer.title = meal.display_name
	offer.icon = meal.icon
	offer.price = meal.price
	offer.can_buy = progress.can_eat(meal)
	offer.buy = progress.eat.bind(meal)
	offer.sound = EAT_SOUND
	var note: String = "Come na hora e vale por %d lutas." % meal.fights
	if progress.meal == meal:
		note = "Ainda vale por %d." % progress.meal_fights
		if progress.meal_fights >= meal.fights:
			offer.sold_text = "Na barriga"
	elif progress.meal != null:
		note = "No lugar de: %s." % progress.meal.display_name
	offer.details = "%s\n%s" % [meal.description, note]
	return offer


func _offer_gear(piece: GearData) -> Offer:
	var progress: HeroProgress = GameState.progress
	var offer := Offer.new()
	offer.title = piece.display_name
	offer.icon = piece.icon
	offer.price = piece.price
	offer.can_buy = progress.can_acquire(piece)
	offer.buy = progress.acquire.bind(piece)
	offer.sold_text = "Comprado" if progress.has_owned(piece) else ""
	offer.details = "%s\nPeça única: só tem nesta loja." % piece.description
	return offer


func _offer_stitch() -> Offer:
	var progress: HeroProgress = GameState.progress
	var offer := Offer.new()
	offer.title = "Costurar: %s" % progress.keepsake.display_name
	offer.icon = STITCH_ICON
	offer.is_stitch = true
	offer.can_buy = progress.can_stitch()
	offer.buy = progress.stitch
	offer.sound = STITCH_SOUND
	if progress.has_stitch_left():
		offer.price = progress.stitch_price()
		var next: KeepsakeData = progress.keepsake.after_stitches(progress.stitches_on(progress.keepsake) + 1)
		offer.details = "Fica assim: %s" % next.description
	else:
		offer.sold_text = "No capricho"
		offer.details = progress.worn(progress.keepsake).description
	return offer


func _build_rows() -> void:
	for label: Label in _labels:
		label.queue_free()
	_labels.clear()
	_prices.clear()
	for i: int in _offers.size() + 1:
		var label := Label.new()
		label.position = Vector2(0, i * ROW)
		label.size = Vector2(_list.size.x, ROW)
		label.mouse_filter = Control.MOUSE_FILTER_STOP
		label.mouse_entered.connect(_move_to.bind(i))
		label.gui_input.connect(_on_row_input.bind(i))
		_list.add_child(label)
		_labels.append(label)
		var price := Label.new()
		price.size = label.size
		price.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
		price.mouse_filter = Control.MOUSE_FILTER_IGNORE
		label.add_child(price)
		_prices.append(price)


func _move_to(index: int) -> void:
	if index != _index:
		MenuSounds.move()
	_select(index)


func _select(index: int) -> void:
	_index = index
	_coins.text = "%d moedas" % GameState.progress.coins
	for i: int in _labels.size():
		var offer: Offer = _offers[i] if i < _offers.size() else null
		_labels[i].text = ("> " if i == index else "  ") + (offer.title if offer != null else LEAVE)
		_prices[i].text = ""
		var color: Color = GOLD_LIGHT if i == index else MUTED
		if offer != null:
			_prices[i].text = offer.sold_text if offer.sold_text != "" else str(offer.price)
			if not offer.can_buy:
				color = DISABLED
		_labels[i].add_theme_color_override("font_color", color)
		_prices[i].add_theme_color_override("font_color", color)
	var is_offer: bool = index < _offers.size()
	_icon.texture = _offers[index].icon if is_offer else null
	_details.text = _offers[index].details if is_offer else "Volte sempre. Vivo, de preferência."


func _confirm() -> void:
	if _index == _offers.size():
		_close()
		return
	var offer: Offer = _offers[_index]
	if offer.can_buy:
		AudioBus.play(offer.sound)
		offer.buy.call()
		_speech.text = _talk.stitch_thanks if offer.is_stitch else _talk.thanks_for(_purchases, GameState.hero_or_default().display_name)
		_purchases += 1
		_offers = _current_offers()
	else:
		MenuSounds.denied()
		if offer.is_bag_full:
			_speech.text = _talk.full_bag
		elif offer.sold_text == "":
			_speech.text = _talk.no_coins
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
