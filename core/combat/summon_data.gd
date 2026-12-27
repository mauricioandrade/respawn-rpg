class_name SummonData
extends Resource
## Criatura invocada: ataca sozinha no fim do turno e absorve parte do dano.

@export var display_name: String
@export var sprite: Texture2D
@export var tint: Color = Color.WHITE
## Com poder 0, ela não ataca.
@export var power: float
## Parte da vida máxima que ela devolve ao herói no fim de cada turno.
@export var heal_ratio: float
@export var turns: int
@export var limit: int
## Parte do dano recebido que cada um absorve (0.12 = 12%).
@export var absorption: float
## Força extra com a barra do herói cheia (0.5 = 50% a mais).
@export var full_gauge_bonus: float
## O que cada golpe dela faz com o golpe anunciado pelo alvo.
@export var intent_effect: SkillData.IntentEffect = SkillData.IntentEffect.NONE
## Animação do golpe dela.
@export var effect: EffectData
