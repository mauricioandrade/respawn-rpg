class_name AilmentData
extends Resource
## Mal que um golpe deixa no herói e que cobra vida no fim do turno. Nunca derruba sozinho.

@export var status: StringName
@export var turns: int
## Parte da vida máxima que tira por turno.
@export var life_ratio_per_turn: float
