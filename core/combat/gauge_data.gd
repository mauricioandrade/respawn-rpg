class_name GaugeData
extends Resource
## Barra própria de um herói, como Autoridade ou Tilt.

@export var display_name: String
@export var maximum: int
@export var gain_when_hit: int
@export var gain_when_hit_defending: int
## Ao encher, o herói perde o próximo turno e a barra volta para value_after_lost_turn.
@export var loses_turn_when_full: bool
@export var value_after_lost_turn: int
