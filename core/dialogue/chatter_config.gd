class_name ChatterConfig
extends Resource
## Quanto os heróis falam durante as lutas. Os valores ficam em data/chatter_config.tres.

## Frases por luta, para não cansar.
@export var common_limit: int
@export var boss_limit: int
## Chance de falar em cada momento. O que não está aqui nunca fala.
@export var chances: Dictionary[BattleLines.Moment, float] = {}
## Parte da vida em que ele acha que está no fim.
@export var low_life: float
