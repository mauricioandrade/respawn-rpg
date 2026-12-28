class_name ItemData
extends Resource
## Item usável em batalha. Um .tres por item em data/items/.

@export var id: StringName
@export var display_name: String
@export var description: String
@export var icon: Texture2D
## Parte da vida máxima recuperada (0.4 = 40%).
@export var life_ratio: float
## Parte da magia máxima recuperada.
@export var magic_ratio: float
@export var clears_ailments: bool = false
## Item de arremesso: o dano no alvo. Zero: é para o próprio herói.
@export var power: float
## Derruba a magia que o alvo está preparando.
@export var breaks_spell: bool = false
## Preço no vendedor, em moedas.
@export var price: int
@export var effect: EffectData
## Quantos cabem na bolsa. As contas de docs/DIFICULDADE.md dependem deste limite.
@export var max_carried: int = 3


func needs_target() -> bool:
	return power > 0.0


## life_bonus: o que as peças do herói somam na cura.
func describe(life_bonus: float = 0.0) -> String:
	return description if life_ratio <= 0.0 else description % roundi((life_ratio + life_bonus) * 100.0)
