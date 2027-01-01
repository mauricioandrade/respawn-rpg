class_name SkillData
extends Resource
## Habilidade ou ataque. Um .tres por habilidade em data/skills/.

enum Scope { HERO, ENEMY, ALL_ENEMIES }
## O que a habilidade faz com o golpe anunciado pelo inimigo.
enum IntentEffect {
	NONE,
	CANCEL, ## perde a vez e o golpe
	DELAY, ## perde a vez, mas o golpe fica para o turno seguinte
}

## O que a habilidade faz com as cartas de quem luta com baralho.
enum CardUse {
	NONE,
	PLAY, ## joga a escolhida
	KEEP, ## guarda a escolhida na manga
	REPEAT, ## joga de novo a última
	PLAY_HAND, ## joga a mão inteira
	REDRAW, ## troca a mão inteira
	PLAY_NEXT, ## joga a escolhida e a próxima do baralho
	PLAY_UNTIL_REPEAT, ## joga as do topo do baralho até sair uma cor repetida, com ela junto
	PLAY_WITH_SLEEVE, ## joga a escolhida e a da manga
}

@export var id: StringName
@export var display_name: String
@export_multiline var description: String
## Desenho de 24x24 que o menu da luta mostra.
@export var icon: Texture2D
## Quem recebe a habilidade.
@export var scope: Scope = Scope.HERO
## Jeitos de usar, como beber ou arremessar. Com eles, a habilidade só abre a escolha.
@export var variants: Array[SkillData] = []
## Não gasta ação do turno.
@export var is_free: bool
## Só dá para usar uma vez em cada luta.
@export var is_once_per_battle: bool

@export_group("Animação")
@export var effect: EffectData
## Toca junto quando o golpe consome um estado do alvo.
@export var consumed_effect: EffectData

@export_group("Custo")
@export var magic_cost: int
## Gasta toda a magia. magic_cost vira o mínimo para usar.
@export var empties_magic: bool
@export var gauge_cost: int
## Doses de cada tinta, na ordem de LabData. Vazio: não usa tinta.
@export var ink_cost: Array[int] = []

@export_group("Dano")
## Com poder 0, a habilidade não causa dano.
@export var power: float
## Poder somado conforme a vida que falta ao alvo.
@export var missing_life_power: float
## Poder somado por ponto da barra que o golpe gasta.
@export var power_per_gauge: float
## Poder somado por ponto de magia que o golpe gasta.
@export var power_per_magic: float
## Poder somado conforme a vida que falta ao herói.
@export var own_missing_life_power: float
## Quanto o dano pesa na Concentração (2.0 = o dobro).
@export var concentration_multiplier: float = 1.0
## Quantas vezes o golpe acerta.
@export var hits: int = 1
## Quantas vezes o golpe pula de inimigo em inimigo. Sozinho, o mesmo leva todas. 0: não pula.
@export var bounces: int

@export_group("Estado")
@export var applied_status: StringName
## Estado que o golpe consome para multiplicar o dano.
@export var consumed_status: StringName
@export var consumed_multiplier: float = 1.0
## Só acerta quem está com este estado.
@export var required_status: StringName
@export var intent_effect: IntentEffect = IntentEffect.NONE
## O efeito acima não pega em magia sendo preparada.
@export var spares_spells: bool

## Maldição que fica no alvo.
@export var curse: CurseData
## O que ela faz com o óleo e o fogo do chão, antes de acertar.
@export var floor_effect: FloorData.Effect = FloorData.Effect.NONE

@export_group("Marcas")
## Marcas que o golpe deixa no alvo, mais um tanto por ponto que a barra tinha antes dele.
@export var marks: int
@export var marks_per_gauge: float
## Marcas a mais com o chão em chamas.
@export var marks_on_fire: int
## Poder somado por marca que o alvo já tem.
@export var power_per_mark: float
@export var spends_marks: bool
## O próximo golpe que gastaria as marcas não gasta.
@export var saves_next_marks: bool
## Só pega em quem tem pelo menos estas marcas.
@export var marks_needed: int
## Derruba de vez quem está com esta parte da vida ou menos (0.3 = 30%). Chefe só leva o dano.
@export var execution_life: float

@export_group("Tintas")
## Doses que voltam, sempre na tinta que mais falta.
@export var ink_gain: int
@export var refills_inks: bool
@export var drink: DrinkData
## Doses que entram todas juntas e não contam na toxicidade.
@export var extra_drinks: Array[DrinkData] = []
## Tira tudo o que ele bebeu e devolve estas doses de cada tinta por efeito tirado. 0: não tira nada.
@export var inks_per_drink: int
## O mesmo, mas cada efeito tirado vira esta parte da vida máxima.
@export var heal_per_drink: float

@export_group("Cartas")
@export var card_use: CardUse = CardUse.NONE
## Força das cartas jogadas por ela (0.8 = 80%).
@export var card_strength: float = 1.0
## Quantas vezes a última carta é repetida, e quanto de força cada vez perde (0.2 = 20%).
@export var card_repeats: int = 1
@export var card_falloff: float
## Cor que a mão inteira passa a ter, até onde o baralho deixar.
@export var gathered_card: CardData
## Carta que passa a ser a próxima do baralho.
@export var next_card: CardData
## Força da próxima carta jogada (1.5 = 50% a mais).
@export var next_card_multiplier: float = 1.0
## Para o golpe de uma carta: parte da vida que volta quando ela fecha três iguais.
@export var heal_on_same: float

@export_group("Mira")
## O golpe sai certo ou torto conforme a mira do herói.
@export var follows_aim: bool
## Animação quando sai torto.
@export var crooked_effect: EffectData
## Quantas das próximas flechas vão certas.
@export var steady_shots: int
@export var next_shot_multiplier: float = 1.0

@export_group("Efeito no herói")
## Escondido neste turno, ele escapa desta parte do dano, mais um tanto por ponto da barra.
## Com 1.0 os golpes nem pegam: nada do que vem junto com eles vale.
@export var evasion: float
@export var evasion_per_gauge: float
## Até o próximo turno, ele recebe esta parte a mais de dano.
@export var exposure: float
@export var gauge_gain: int
@export var empties_gauge: bool
## Pontos da barra que voltam se o alvo está com weak_life da vida ou menos (0.3 = 30%).
@export var gauge_on_weak: int
@export var weak_life: float
## Parte da barra gasta que volta depois do golpe (0.5 = metade).
@export var gauge_returned: float
@export var magic_restored: int
## Parte do dano que volta como vida (0.3 = 30%).
@export var life_steal: float
## Parte da vida máxima que ele recupera na hora.
@export var heal_ratio: float
## O mesmo, por ponto da barra que a habilidade gasta.
@export var heal_per_gauge: float
## Tira todos os males que os inimigos deixaram nele.
@export var clears_ailments: bool
## A próxima habilidade que gasta magia sai de graça.
@export var makes_next_free: bool
## Os espíritos em campo agem na hora, com esta força. 0: esperam o fim do turno.
@export var summon_strength: float
## Recolhe o espírito mais antigo em campo. Sem nenhum, não dá para usar.
@export var takes_summon: bool
## Aparece no herói enquanto a vantagem acima, ou a da próxima carta, não é gasta.
@export var hero_status: StringName
@export var summon: SummonData
## Chama quantos couberem em campo, e não só um.
@export var fills_summons: bool
@export var barrier: BarrierData


## Se o jogador precisa escolher uma carta da mão.
func needs_card() -> bool:
	return card_use in [CardUse.PLAY, CardUse.KEEP, CardUse.PLAY_NEXT, CardUse.PLAY_WITH_SLEEVE]


## Se ela tira do herói o que ele bebeu.
func flushes_drinks() -> bool:
	return inks_per_drink > 0 or heal_per_drink > 0.0


func needs_target() -> bool:
	return scope == Scope.ENEMY
