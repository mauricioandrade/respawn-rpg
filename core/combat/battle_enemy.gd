class_name BattleEnemy
extends Combatant
## Estado de um inimigo durante a batalha.

var data: EnemyData

## O que fizeram com o golpe anunciado neste turno.
var blocked: SkillData.IntentEffect = SkillData.IntentEffect.NONE

var _move_index: int = 0
# Quem acabou de perder a vez não perde a seguinte, senão nunca mais agiria.
var _just_skipped: bool = false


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
	_just_skipped = false


func can_be_blocked() -> bool:
	return blocked == SkillData.IntentEffect.NONE and not _just_skipped


## Passa a vez sem agir. O golpe adiado continua sendo o próximo.
func skip_turn() -> void:
	if blocked == SkillData.IntentEffect.CANCEL:
		advance_intent()
	blocked = SkillData.IntentEffect.NONE
	_just_skipped = true
