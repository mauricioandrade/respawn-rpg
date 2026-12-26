class_name ItemData
extends Resource
## Item usável em batalha. Um .tres por item em data/items/.

@export var id: StringName
@export var display_name: String
## Parte da vida máxima recuperada (0.4 = 40%).
@export var life_ratio: float
## Preço no vendedor, em moedas.
@export var price: int
@export var effect: EffectData
## Quantos cabem na bolsa. As contas de docs/DIFICULDADE.md dependem deste limite.
@export var max_carried: int = 3
