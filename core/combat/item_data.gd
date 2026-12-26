class_name ItemData
extends Resource
## Item usável em batalha. Um .tres por item em data/items/.

@export var id: StringName
@export var display_name: String
## Parte da vida máxima recuperada (0.4 = 40%).
@export var life_ratio: float
@export var effect: EffectData
