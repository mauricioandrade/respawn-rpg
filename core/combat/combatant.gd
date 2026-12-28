class_name Combatant
extends RefCounted
## Vida e estados de quem está na batalha.

var life: float
var max_life: float
## Tudo o que já perdeu, mesmo que tenha curado depois.
var damage_taken: float = 0.0
var statuses: Array[StringName] = []


func _init(maximum: float) -> void:
	max_life = maximum
	life = maximum


func is_alive() -> bool:
	return life > 0.0


func missing_life_ratio() -> float:
	return 1.0 - life / max_life


func take_damage(amount: float) -> void:
	damage_taken += minf(life, amount)
	life = maxf(0.0, life - amount)


## Devolve quanto curou de fato.
func heal(amount: float) -> float:
	var before: float = life
	life = minf(max_life, life + amount)
	return life - before
