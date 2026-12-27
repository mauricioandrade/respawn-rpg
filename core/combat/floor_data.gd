class_name FloorData
extends Resource
## Números e textos do chão de batalha, que pode ficar com óleo e pegar fogo.

enum State { CLEAN, OIL, FIRE }
## O que uma habilidade ou um golpe faz com o chão.
enum Effect {
	NONE,
	SPILL, ## derrama óleo; em cima do fogo, queima junto e nada muda
	LIGHT, ## acende o óleo
	DOUSE, ## apaga o fogo
}

@export_group("Fogo")
## Turnos que ele dura, contando o turno em que pegou.
@export var burn_turns: int
## Parte da vida máxima que o herói perde por turno.
@export var hero_life_ratio: float
## Quanto da queimadura passa quando o herói defende.
@export var defend_multiplier: float
## Dano por turno em cada inimigo. Ignora a defesa.
@export var enemy_damage: float
## Quebra a couraça de quem tem este nome em EnemyData.shell_breaker.
@export var shell_breaker: StringName
## Fica em quem estava mergulhado quando o fogo pegou.
@export var stun: CurseData

@export_group("Tela")
@export var light_name: String
@export var light_description: String
@export var light_effect: EffectData
@export var burn_effect: EffectData
