class_name LabData
extends Resource
## Tintas que o herói carrega e quantas fórmulas o corpo dele aguenta.

@export var ink_names: Array[String] = []
@export var ink_colors: Array[Color] = []
## Doses de cada tinta. A luta começa com todas cheias.
@export var maximum: int

@export_group("Toxicidade")
## Doses bebidas que ele aguenta ao mesmo tempo. Na seguinte, perde uma ação e todas somem.
@export var dose_limit: int
@export var overdose_message: String
@export var overdose_effect: EffectData
