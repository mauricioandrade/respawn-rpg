class_name GaugeData
extends Resource
## Barra própria de um herói, como Autoridade ou Tilt.

@export var display_name: String
## Até 5 letras, para o painel da batalha. Vazio: usa o começo do nome.
@export var short_name: String
@export var maximum: int
@export var gain_when_hit: int
@export var gain_when_hit_defending: int
## Quanto muda quando ele se defende. Negativo: perde o embalo.
@export var change_when_defending: int
## Ao encher, o herói perde o próximo turno e a barra volta para value_after_lost_turn.
@export var loses_turn_when_full: bool
@export var value_after_lost_turn: int

@export_group("Cobrança")
## Cheio, tira esta parte da vida máxima (0.3 = 30%). Nunca derruba. 0: não cobra.
@export var life_charged_when_full: float
@export var value_after_charge: int
@export var charge_message: String
@export var charge_effect: EffectData
