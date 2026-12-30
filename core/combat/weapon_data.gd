class_name WeaponData
extends Resource
## O que a arma forjada muda na luta, em um nível de um caminho. Sem mexer em nada, é a arma de sempre.

## O que o jogador lê: a vantagem e o preço.
@export var gain: String
@export var price: String
@export_group("Golpes e proteção")
@export var hit_multiplier: float = 1.0
@export var taken_multiplier: float = 1.0
## Soma no multiplicador de quem consome um estado do alvo.
@export var consumed_bonus: float = 0.0
## Soma na magia máxima.
@export var magic_change: int = 0
@export_group("Barra")
@export var starting_gauge: int = 0
@export_group("Espíritos")
@export var summon_turns: int = 0
@export var summon_multiplier: float = 1.0
@export_group("Mira")
## Flechas tortas seguidas a menos.
@export var crooked_cut: int = 0
@export var ricochet_multiplier: float = 1.0
@export_group("Esconderijo")
## Parte do dano de que ele deixa de escapar. Não vale para quem escapa de tudo.
@export var evasion_cut: float = 0.0
@export_group("Marcas")
@export var starting_marks: int = 0
## Soma na parte do ataque que cada marca tira por turno.
@export var mark_ratio_bonus: float = 0.0
@export_group("Tintas")
## De quantos em quantos ataques básicos volta uma dose a mais. 0: nunca.
@export var bonus_ink_every: int = 0
@export var dose_limit_cut: int = 0
@export_group("Cartas")
## Cartas do baralho à vista, além da próxima.
@export var extra_visible_cards: int = 0
## Magia que deixa de voltar ao trocar a mão.
@export var redraw_magic_cut: int = 0
