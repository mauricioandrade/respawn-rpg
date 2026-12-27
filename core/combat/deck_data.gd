class_name DeckData
extends Resource
## Baralho de um herói que luta com cartas.

@export var cards: Array[CardData] = []
## Quantas de cada carta entram no baralho.
@export var copies: int
@export var hand_size: int

@export_group("Combinações")
## Cartas seguidas que formam uma combinação: todas iguais ou todas diferentes.
@export var combo_length: int
## Quanto cresce o efeito da última quando todas são iguais.
@export var same_multiplier: float = 1.0
