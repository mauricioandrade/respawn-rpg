class_name EnemyMoveData
extends Resource
## Golpe de um inimigo.

@export var id: StringName
@export var display_name: String
@export var power: float
## Golpe forte: a tela destaca o aviso.
@export var is_heavy: bool
@export var effect: EffectData

@export_group("Magia")
## Falha se ele perder esta parte da vida máxima antes de lançar. 0: é golpe comum.
@export var concentration: float

@export_group("Efeitos")
## Poder somado a cada vez que ele já usou este golpe na luta.
@export var power_per_use: float
## Parte do dano que volta como vida para quem bateu.
@export var drain: float
## Parte da vida máxima que cada aliado de pé recupera, contando ele mesmo.
@export var heal_ratio: float
## Força dos golpes de todos os aliados, por rally_turns turnos.
@export var rally_multiplier: float = 1.0
@export var rally_turns: int
## Pega no herói que não estiver defendendo.
@export var ailment: AilmentData
## Derruba a barreira do herói antes de acertar.
@export var breaks_barrier: bool

@export_group("Chão")
## O que ele faz com o óleo e o fogo do chão, depois de acertar.
@export var floor_effect: FloorData.Effect = FloorData.Effect.NONE
## Quanto o golpe cresce com o chão em chamas (1.4 = 40% a mais).
@export var burning_multiplier: float = 1.0
## Mergulha no óleo e fica fora de alcance até o golpe seguinte.
@export var dives: bool


func is_spell() -> bool:
	return concentration > 0.0
