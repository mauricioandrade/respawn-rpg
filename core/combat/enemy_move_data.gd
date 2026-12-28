class_name EnemyMoveData
extends Resource
## Golpe de um inimigo.

@export var id: StringName
@export var display_name: String
@export var power: float
## Golpe forte: a tela destaca o aviso.
@export var is_heavy: bool
@export var effect: EffectData
## O que ele diz antes de bater. Vazio: não diz nada.
@export var taunt: String
## O que o herói responde ao taunt, na primeira vez da campanha.
@export var answer: DialogueData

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

@export_group("Recurso")
## Magia que ele tira do herói que não estiver defendendo.
@export var magic_drain: int
## Quanto o golpe cresce quando não há magia bastante para tirar.
@export var dry_multiplier: float = 1.0
## Parte da vida máxima que ele recupera por ponto de magia tirado.
@export var heal_per_magic: float
## Tranca a última habilidade usada pelo herói que não estiver defendendo, por estes turnos.
@export var lock_turns: int

@export_group("Espelho")
## Parte do dano da última habilidade do herói que vira poder do golpe. 0: golpe comum.
@export var mirror_ratio: float
## Poder máximo do golpe devolvido. O mínimo é power.
@export var mirror_limit: float

@export_group("Vida do herói")
## Parte da vida máxima do herói que o golpe tira, no lugar de power (0.15 = 15%).
@export var life_ratio: float
## Parte somada a cada vez que ele já usou este golpe na luta.
@export var life_ratio_per_use: float
## Habilidade que, usada neste turno, deixa o golpe com punished_life_ratio.
@export var punished_skill: StringName
## O mesmo, com a barra do herói cheia até esta parte. 0: não olha a barra.
@export var punished_gauge: float
@export var punished_life_ratio: float

@export_group("Roubo")
## Parte das moedas que ele leva do herói que não estiver defendendo. Elas voltam com a vitória.
@export var coin_ratio: float
## Parte da vida máxima que ele recupera quando consegue levar alguma.
@export var heal_per_theft: float
## Esvazia a tinta mais cheia do herói que não estiver defendendo.
@export var empties_ink: bool
## Quanto muda a barra do herói que não estiver defendendo.
@export var gauge_change: int
## Parte das marcas do próprio inimigo que somem, se o herói não estiver defendendo (1.0 = todas).
@export var mark_loss: float
## Descarta a carta mais forte da mão do herói que não estiver defendendo.
@export var discards_best_card: bool

@export_group("Chão")
## O que ele faz com o óleo e o fogo do chão, depois de acertar.
@export var floor_effect: FloorData.Effect = FloorData.Effect.NONE
## Quanto o golpe cresce com o chão em chamas (1.4 = 40% a mais).
@export var burning_multiplier: float = 1.0
## Mergulha no óleo e fica fora de alcance até o golpe seguinte.
@export var dives: bool


func is_spell() -> bool:
	return concentration > 0.0


## Ele olha a barra do herói para bater mais forte?
func watches_gauge() -> bool:
	return punished_gauge > 0.0
