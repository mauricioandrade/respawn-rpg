class_name DrinkData
extends Resource
## O que uma fórmula faz em quem bebe.

## Estado que aparece no herói enquanto ela vale.
@export var status: StringName
@export var turns: int
@export var attack_multiplier: float = 1.0
@export var defense_multiplier: float = 1.0
## Parte da vida máxima que volta no fim de cada turno.
@export var heal_ratio: float
