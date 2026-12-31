class_name BattleEvent
extends RefCounted
## Algo que aconteceu na batalha. A tela só lê e anima.

enum Type {
	TURN_STARTED, ## amount: número do turno
	TURN_LOST, ## key: estado que tirou o turno. Vazio: foi a barra cheia
	INTENT, ## source: inimigo; key: golpe que ele vai usar
	ACTION, ## source: quem age; key: habilidade, item ou golpe; amount: 1 se o tiro sai torto
	RICOCHET, ## target: quem a flecha torta acerta de verdade
	AIM_CHANGED, ## amount: BattleHero.Aim da próxima flecha
	DAMAGE, ## amount: dano com decimais
	EXECUTED, ## target: inimigo derrubado de uma vez; o dano vem no DAMAGE seguinte
	HEAL,
	MAGIC_CHANGED, ## amount: valor novo
	GAUGE_CHANGED, ## amount: valor novo
	KEPT_COOL, ## a barra encheu e só tira uma ação do próximo turno
	LIFE_CHARGED, ## amount: vida cobrada pela barra cheia
	CHARGE_HURT, ## target: inimigo que apanhou de quem veio cobrar; amount: dano
	SECOND_WIND, ## caiu abaixo da metade da vida e se reergueu
	STATUS_ADDED, ## key: estado
	STATUS_REMOVED, ## key: estado
	STATUS_SPARED, ## o golpe aproveitou o estado, mas ele ficou; key: estado
	CURSE_ENDED, ## key: estado da maldição que acabou
	PUNISHED, ## target: inimigo castigado por bater; amount: dano; key: estado da maldição ou da barreira
	RECOVERY_DENIED, ## target: inimigo que ia se curar ou ser reforçado; key: estado da maldição
	BARRIER_ADDED, ## key: estado no herói
	BARRIER_ENDED, ## key: estado no herói
	MARKS_CHANGED, ## target: inimigo; amount: valor novo
	MARKS_HURT, ## target: inimigo; amount: dano das marcas no fim do turno
	CURSE_HURT, ## target: inimigo; amount: dano no fim do turno; key: estado da maldição
	INK_CHANGED, ## target: qual tinta, na ordem de LabData; amount: doses
	DRINK_ADDED, ## key: estado da dose, uma vez por dose; amount: 1 se conta na toxicidade
	DRINK_ENDED, ## key: estado da dose; amount: 1 se contava na toxicidade
	OVERDOSE, ## bebeu demais e perdeu uma ação
	HAND_CHANGED,
	CARD_PLAYED, ## target: quem ela atinge; key: carta; amount: CardHand.Combo
	INTENT_BLOCKED, ## key: golpe que não vai sair neste turno
	CONCENTRATION_CHANGED, ## target: inimigo; amount: parte que ainda resta, de 0 a 1
	SPELL_BROKEN, ## target: inimigo que levou dano demais; key: magia que falhou
	ENEMY_HEALED, ## target: inimigo; amount: vida que voltou
	RALLIED, ## target: inimigo que passou a bater mais forte
	RALLY_ENDED, ## target: inimigo
	AILMENT_ADDED, ## key: estado no herói
	AILMENT_HURT, ## amount: dano no fim do turno; key: estado
	AILMENT_ENDED, ## key: estado
	PHASE_STARTED, ## source: chefe; amount: etapa, a partir de 0
	TURN_SKIPPED, ## source: inimigo que perdeu a vez
	SHELL_BROKEN, ## target: inimigo que perdeu a couraça
	SHELL_RESTORED, ## target: inimigo que a recuperou
	BOOST_ADDED, ## vantagem guardada no herói até a próxima habilidade ou carta; key: estado
	BOOST_ENDED, ## key: estado
	COVER_STARTED, ## target: inimigo protegido por outro
	COVER_ENDED, ## target: inimigo que ficou sem proteção
	MAGIC_DRAINED, ## source: inimigo; amount: magia que tirou do herói
	COINS_STOLEN, ## source: inimigo; amount: moedas que levou
	BLUNTED, ## o golpe do herói não tira nada; target: inimigo
	DODGED, ## source: inimigo que bateu no vazio
	SKILL_LOCKED, ## key: habilidade do herói; amount: turnos
	SKILL_UNLOCKED, ## key: habilidade do herói
	DEFENDED,
	FLOOR_CHANGED, ## amount: FloorData.State novo; target: turnos de fogo que faltam
	FLOOR_LIT, ## o herói gastou a ação para acender o óleo
	BURNED, ## target: quem o fogo do chão queimou; amount: dano
	SUBMERGED, ## target: inimigo que mergulhou no óleo
	SURFACED, ## target: inimigo que voltou; amount: 1 se subiu tonto por causa do fogo
	SUMMONED, ## entra depois dos que já estão em campo
	SUMMON_ATTACK, ## amount: qual deles, a partir de 0
	SUMMON_HEAL, ## amount: qual deles, a partir de 0; a cura vem no HEAL seguinte
	SUMMON_ENDED, ## amount: qual deles saiu, a partir de 0
	TALK, ## target: inimigo que chegou à vida em que conversa com o herói
	REVIVED, ## o herói caiu e levantou; key: a peça que o levantou; a cura vem no HEAL seguinte
	DEATH,
	FINISHED, ## amount: Battle.Outcome
}

## Índice que representa o herói em source e target. De 0 em diante, são os inimigos.
const HERO: int = -1
## Em target, quando a ação atinge todos os inimigos de pé.
const ALL_ENEMIES: int = -2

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
