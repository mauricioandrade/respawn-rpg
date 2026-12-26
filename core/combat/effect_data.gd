class_name EffectData
extends Resource
## Animação de uma habilidade, golpe ou item. Um .tres por efeito em data/effects/.
## As regras não olham para isto; quem toca é a tela de batalha.

enum Motion {
	NONE,
	CAST, ## canaliza parado e solta em release_time
	STRIKE, ## avança e encosta em hit_time
}

@export var motion: Motion = Motion.NONE
@export var release_time: float
## Quando o resultado aparece. O resto da animação continua por cima.
@export var hit_time: float
@export var steps: Array[EffectStep] = []

@export_group("Avanço")
## 0 = só um passo à frente, 1 = até encostar no alvo.
@export var reach: float
## Altura do pulo durante o avanço.
@export var leap: float

@export_group("Peso")
## Quanto o cenário escurece, de 0 a 1.
@export_range(0.0, 1.0) var dim: float
## Quanto a câmera se aproxima, de 0 a 1.
@export_range(0.0, 1.0) var zoom: float
## Segundos em que tudo congela no impacto.
@export var hit_stop: float
## Número de dano grande.
@export var is_big: bool
