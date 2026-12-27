class_name CurseData
extends Resource
## Maldição que fica no inimigo por alguns turnos ou até ele bater.

## Estado que aparece no inimigo enquanto ela vale.
@export var status: StringName
## Com 0, ela vale até ele usar o golpe.
@export var turns: int
@export var defense_multiplier: float = 1.0
## Força do golpe dele (0.5 = metade).
@export var hit_multiplier: float = 1.0

## Enquanto vale, ele não recupera vida nem couraça e ninguém o reforça.
@export var blocks_recovery: bool

## Vida que ela tira no fim de cada turno, em partes do ataque do herói. Ignora a defesa.
@export var attack_ratio_per_turn: float

@export_group("Castigo")
## Parte do dano que ele causou e que volta nele (1.0 = tudo).
@export var returned_damage: float
## Dano que ele sofre se bater mesmo assim.
@export var punish_power: float
## Marcas que ganha junto.
@export var punish_marks: int
