class_name BattleEvent
extends RefCounted
## Algo que aconteceu na batalha. A tela só lê e anima.

enum Type {
	TURN_STARTED, ## amount: número do turno
	TURN_LOST,
	INTENT, ## source: inimigo; key: golpe que ele vai usar
	ACTION, ## source: quem age; key: habilidade, item ou golpe
	DAMAGE, ## amount: dano com decimais
	HEAL,
	MAGIC_CHANGED, ## amount: valor novo
	GAUGE_CHANGED, ## amount: valor novo
	STATUS_ADDED, ## key: estado
	STATUS_REMOVED, ## key: estado
	DEFENDED,
	SUMMONED, ## amount: quantos em campo
	SUMMON_ATTACK, ## amount: qual deles, a partir de 0
	SUMMON_ENDED, ## amount: quantos em campo
	DEATH,
	FINISHED, ## amount: Battle.Outcome
}

## Índice que representa o herói em source e target. De 0 em diante, são os inimigos.
const HERO: int = -1

var type: Type
var source: int
var target: int
var amount: float
var key: StringName


func _init(
	event_type: Type, from: int = HERO, to: int = HERO, value: float = 0.0, name: StringName = &""
) -> void:
	type = event_type
	source = from
	target = to
	amount = value
	key = name
