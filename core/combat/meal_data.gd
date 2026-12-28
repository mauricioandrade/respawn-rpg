class_name MealData
extends Resource
## Marmita: vale por algumas lutas, e só uma por vez. Um .tres por marmita em data/meals/.

@export var id: StringName
@export var display_name: String
@export var description: String
@export var icon: Texture2D
@export var price: int
## Por quantas lutas ela vale. Fugir também conta.
@export var fights: int = 4

@export_group("O que muda")
@export var life_multiplier: float = 1.0
@export var magic_multiplier: float = 1.0
@export var hit_multiplier: float = 1.0
@export var taken_multiplier: float = 1.0
