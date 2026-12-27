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

@export_group("Castigo")
## Dano que ele sofre se bater mesmo assim.
@export var punish_power: float
## Marcas que ganha junto.
@export var punish_marks: int
