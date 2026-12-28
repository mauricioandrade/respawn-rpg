class_name DrinkData
extends Resource
## O que uma fórmula faz em quem bebe.

## Estado que aparece no herói enquanto ela vale.
@export var status: StringName
@export var turns: int
@export var attack_multiplier: float = 1.0
## Dano dos golpes dele (1.5 = 50% a mais). O dos espíritos não muda.
@export var hit_multiplier: float = 1.0
@export var defense_multiplier: float = 1.0
## Parte da vida máxima que volta no fim de cada turno.
@export var heal_ratio: float
## As habilidades não gastam a barra dele.
@export var spares_gauge: bool
## A barra cheia não tira o turno dele.
@export var keeps_turn: bool
