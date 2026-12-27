class_name MarkData
extends Resource
## Marcas que o herói acumula em cada inimigo, como o sangramento ou os anos de Pena.

@export var display_name: String
## O que aparece ao lado da barra do inimigo, com o número de marcas.
@export var plate_format: String = "%d"
@export var color: Color = Color.WHITE
@export var maximum: int
## Quantas somem no fim de cada turno.
@export var lost_per_turn: int

@export_group("Dano por turno")
## Vida que cada marca tira no fim do turno, em partes do ataque do herói. Ignora a defesa.
@export var attack_ratio_per_mark: float
@export var effect: EffectData
