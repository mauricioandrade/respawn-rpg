class_name BarrierData
extends Resource
## Proteção que fica no herói por alguns turnos e queima quem bate nele.

## Estado que aparece no herói enquanto ela vale.
@export var status: StringName
## Conta o turno em que ela sobe.
@export var turns: int
## Quanto do dano passa (0.6 = 60%). Não soma com defender: vale o que proteger mais.
@export var damage_multiplier: float = 1.0
## Pontos da barra do herói por 1% da vida que ela segurou.
@export var gauge_per_life: float
## Pontos da barra do herói a cada golpe que ela recebe.
@export var gauge_per_hit: int
## Dano em quem bate, uma vez por turno dele.
@export var burn_power: float
## Parte do golpe que volta em quem bate, contada antes de o herói se proteger (0.5 = metade).
@export var returned_damage: float
## Estado que fica em quem bate.
@export var applied_status: StringName
