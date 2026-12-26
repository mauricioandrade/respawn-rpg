class_name AimData
extends Resource
## Mira de quem nem sempre acerta. O jogador sempre vê, antes de atirar, como sai a próxima.

## Chance de a próxima flecha sair certa (0.4 = 40%).
@export_range(0.0, 1.0) var straight_chance: float
## Depois deste tanto de tortas seguidas, a próxima é certa.
@export var longest_crooked: int
## Força da flecha torta quando ela ricocheteia em outro inimigo.
@export var ricochet_multiplier: float
## Força da flecha torta quando só há um inimigo e ela volta nele.
@export var same_target_multiplier: float
## Animação da flecha depois de bater onde não devia.
@export var ricochet_effect: EffectData
