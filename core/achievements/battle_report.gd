class_name BattleReport
extends RefCounted
## Resumo de uma luta que acabou.

var outcome: Battle.Outcome
var enemy_ids: Array[StringName] = []
var had_boss: bool = false
var items_used: int = 0
var damage_taken: float = 0.0
## Vida que sobrou, de 0 a 1.
var life_ratio: float = 1.0
## Golpes que cada inimigo chegou a usar. Chave: id do inimigo.
var moves_used: Dictionary[StringName, Array] = {}
## Inimigos derrubados pelo fogo do chão.
var burned_down: int = 0


static func of(battle: Battle) -> BattleReport:
	var report := BattleReport.new()
	report.outcome = battle.outcome
	for enemy: BattleEnemy in battle.enemies:
		report.enemy_ids.append(enemy.data.id)
		var moves: Array = report.moves_used.get_or_add(enemy.data.id, [])
		for move: StringName in enemy.used_moves():
			if move not in moves:
				moves.append(move)
		report.had_boss = report.had_boss or enemy.data.is_boss
	report.items_used = battle.items_used
	report.damage_taken = battle.hero.damage_taken
	report.life_ratio = battle.hero.life / battle.hero.max_life
	report.burned_down = battle.burned_down
	return report
