class_name CardHand
extends RefCounted
## Baralho em jogo: a mão, a próxima carta, a que está na manga e a sequência jogada.

## ALL_SAME: a última sai mais forte. ALL_DIFFERENT: a última acerta todos.
enum Combo { NONE, ALL_SAME, ALL_DIFFERENT }

## No lugar da posição na mão, indica a carta guardada na manga.
const SLEEVE: int = -1

var cards: Array[CardData] = []
var sleeve: CardData
var last_played: CardData

var _deck: DeckData
var _pile: Array[CardData] = []
var _discard: Array[CardData] = []
var _sequence: Array[CardData] = []
var _rng: RandomNumberGenerator


func _init(deck: DeckData, rng: RandomNumberGenerator) -> void:
	_deck = deck
	_rng = rng
	for card: CardData in deck.cards:
		for copy: int in deck.copies:
			_discard.append(card)
	_refill()


## Se dá para trazer esta carta para o topo: ainda não está lá e sobra uma fora da mão.
func can_mark(card: CardData) -> bool:
	return next() != card and (card in _pile or card in _discard)


## Traz a carta para o topo do baralho, do monte ou das descartadas.
func mark(card: CardData) -> void:
	var from: Array[CardData] = _pile if card in _pile else _discard
	from.erase(card)
	_pile.append(card)


## A próxima do baralho, sempre à vista.
func next() -> CardData:
	return _pile.back()


## As próximas do baralho, na ordem. Podem vir menos, se o monte estiver no fim.
func upcoming(amount: int) -> Array[CardData]:
	var coming: Array[CardData] = _pile.slice(maxi(0, _pile.size() - amount))
	coming.reverse()
	return coming


## Cartas jogadas que ainda contam para a combinação.
func sequence() -> Array[CardData]:
	return _sequence.duplicate()


func has(index: int) -> bool:
	return sleeve != null if index == SLEEVE else index >= 0 and index < cards.size()


func at(index: int) -> CardData:
	return sleeve if index == SLEEVE else cards[index]


## Tira a carta e já compra outra no lugar.
func take(index: int) -> CardData:
	var card: CardData = at(index)
	_discard.append(card)
	if index == SLEEVE:
		sleeve = null
	else:
		cards.remove_at(index)
		_refill()
	return card


## Perde a carta mais forte da mão e compra outra. A da manga está a salvo.
func discard_best() -> void:
	var best: CardData = cards[0]
	for card: CardData in cards:
		if card.skill.power > best.skill.power:
			best = card
	take(cards.find(best))


## Tira a que está no topo do baralho, sem passar pela mão.
func take_next() -> CardData:
	var card: CardData = _pile.pop_back()
	_discard.append(card)
	_refill()
	return card


## Tira a mão inteira, na ordem.
func take_all() -> Array[CardData]:
	var taken: Array[CardData] = cards.duplicate()
	_discard.append_array(taken)
	cards.clear()
	_refill()
	return taken


func keep(index: int) -> void:
	sleeve = cards[index]
	cards.remove_at(index)
	_refill()


## Se trocar a mão por esta cor traz alguma carta nova dela.
func can_gather(card: CardData) -> bool:
	return card in _pile or card in _discard


## Devolve as outras cores e puxa todas as desta. Se faltar, completa com as próximas do baralho.
func gather(card: CardData) -> void:
	var others: Array[CardData] = cards.filter(func(held: CardData) -> bool: return held != card)
	cards = cards.filter(func(held: CardData) -> bool: return held == card)
	while cards.size() < _deck.hand_size and can_gather(card):
		var from: Array[CardData] = _pile if card in _pile else _discard
		from.erase(card)
		cards.append(card)
	_discard.append_array(others)
	_refill()


## A combinação que esta carta fecharia agora.
func combo_with(card: CardData) -> Combo:
	if _sequence.size() < _deck.combo_length - 1:
		return Combo.NONE
	if _sequence.all(func(played: CardData) -> bool: return played == card):
		return Combo.ALL_SAME
	var seen: Array[CardData] = [card]
	for played: CardData in _sequence:
		if played in seen:
			return Combo.NONE
		seen.append(played)
	return Combo.ALL_DIFFERENT


## Põe a carta na sequência e devolve a combinação que ela fechou. Fechou, começa outra.
func record(card: CardData) -> Combo:
	var combo: Combo = combo_with(card)
	last_played = card
	if combo != Combo.NONE:
		_sequence.clear()
		return combo
	_sequence.append(card)
	if _sequence.size() > _deck.combo_length - 1:
		_sequence.pop_front()
	return combo


# Sempre sobra carta no monte, para a próxima ficar à vista.
func _refill() -> void:
	while cards.size() < _deck.hand_size or _pile.is_empty():
		if _pile.is_empty():
			_shuffle_discard()
		else:
			cards.append(_pile.pop_back())


# As descartadas entram por baixo, embaralhadas.
func _shuffle_discard() -> void:
	assert(not _discard.is_empty(), "Baralho pequeno demais para a mão.")
	while not _discard.is_empty():
		_pile.append(_discard.pop_at(_rng.randi_range(0, _discard.size() - 1)))
