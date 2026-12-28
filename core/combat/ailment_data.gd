class_name AilmentData
extends Resource
## Mal que um golpe deixa no herói. O que cobra vida no fim do turno nunca derruba sozinho.

@export var status: StringName
## Conta o turno em que pegou: com 2, vale também o seguinte inteiro.
@export var turns: int
## Parte da vida máxima que tira por turno.
@export var life_ratio_per_turn: float
## Quanto do dano dos golpes ele passa a receber (1.1 = 10% a mais).
@export var taken_multiplier: float = 1.0
## Quanto do dano dele sai no ataque básico. 0: não tira nada.
@export var basic_multiplier: float = 1.0
## O mesmo, nas habilidades.
@export var skill_multiplier: float = 1.0
## Acaba no primeiro golpe dele que tirar vida.
@export var ends_on_hit: bool
## Ações a menos por turno. Sempre sobra uma.
@export var actions_lost: int
## Perde o turno inteiro. Nunca dois seguidos.
@export var skips_turn: bool
