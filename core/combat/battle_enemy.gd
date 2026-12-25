class_name BattleEnemy
extends Combatant
## Estado de um inimigo durante a batalha.

var data: EnemyData

var _move_index: int = 0


func _init(enemy_data: EnemyData, life_multiplier: float) -> void:
	super(enemy_data.life * life_multiplier)
	data = enemy_data


## O golpe que ele vai usar neste turno, já visível para o jogador.
func intent() -> EnemyMoveData:
	return data.moves[_move_index]


func move_by_id(id: StringName) -> EnemyMoveData:
	for move: EnemyMoveData in data.moves:
		if move.id == id:
			return move
	return null


func advance_intent() -> void:
	_move_index = (_move_index + 1) % data.moves.size()
