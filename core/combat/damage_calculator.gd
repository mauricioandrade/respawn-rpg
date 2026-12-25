class_name DamageCalculator
extends RefCounted
## Fórmula de dano do GDD:
## max(1, poder * ataque / (ataque + defesa) * elemento * modo * variação)

var _config: CombatConfig
var _rng: RandomNumberGenerator


func _init(config: CombatConfig, rng: RandomNumberGenerator) -> void:
	_config = config
	_rng = rng


## Devolve o dano com casas decimais. Quem arredonda é a tela, só para exibir.
## protection_multiplier é a parte do dano que passa pela defesa e pelos espíritos.
func calculate(
	power: float,
	attack: float,
	defense: float,
	element_multiplier: float = 1.0,
	mode_multiplier: float = 1.0,
	protection_multiplier: float = 1.0
) -> float:
	assert(attack > 0.0 and defense >= 0.0, "Ataque deve ser positivo e defesa não pode ser negativa.")
	var variation: float = _rng.randf_range(_config.min_variation, _config.max_variation)
	var damage: float = (
		power * attack / (attack + defense) * element_multiplier * mode_multiplier * variation
	)
	return maxf(_config.minimum_damage, damage * protection_multiplier)
