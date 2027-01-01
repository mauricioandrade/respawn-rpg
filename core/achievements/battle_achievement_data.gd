class_name BattleAchievementData
extends AchievementData
## Terminar uma luta de um certo jeito. O que não for preenchido não importa.

@export var outcome: Battle.Outcome = Battle.Outcome.VICTORY
@export var needs_boss: bool = false
## Vazio: qualquer inimigo.
@export var enemy_ids: Array[StringName] = []
@export var without_items: bool = false
@export var without_damage: bool = false
## Terminar com menos vida do que isto, de 0 a 1.
@export var life_below: float = INF
## Alguém caiu pelo fogo do chão.
@export var by_fire: bool = false


func is_met(facts: AchievementFacts) -> bool:
	var battle: BattleReport = facts.battle
	if battle == null or battle.outcome != outcome:
		return false
	return (
		(battle.had_boss or not needs_boss)
		and (enemy_ids.is_empty() or enemy_ids.any(func(id: StringName) -> bool: return id in battle.enemy_ids))
		and (battle.items_used == 0 or not without_items)
		and (battle.damage_taken <= 0.0 or not without_damage)
		and battle.life_ratio < life_below
		and (battle.burned_down > 0 or not by_fire)
	)
