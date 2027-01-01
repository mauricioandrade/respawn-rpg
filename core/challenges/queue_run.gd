class_name QueueRun
extends RefCounted
## Uma tentativa na Fila dos Vencidos. Luta com uma cópia do progresso: o da campanha não muda.

## A cópia, com o que sobrou de vida, magia, itens e peças.
var progress: HeroProgress
var wins: int = 0
var turns: int = 0
var is_lost: bool = false

var _queue: QueueData
var _hero_id: StringName
var _start: ProgressSnapshot


func _init(queue: QueueData, hero: HeroData, start: ProgressSnapshot, config: CampaignConfig) -> void:
	_queue = queue
	_hero_id = hero.id
	_start = start
	progress = HeroProgress.new(hero.battle, config)
	_rest()


func size() -> int:
	return _queue.stages.size()


func is_finished() -> bool:
	return wins == size()


## Acabou de passar pela fogueira do meio?
func is_at_camp() -> bool:
	return wins == _queue.wins_to_camp


func foe_at(index: int) -> EnemyData:
	return _queue.stages[index].source_for(_hero_id)


func next_enemy() -> EnemyData:
	return _queue.stages[wins].enemy_for(_hero_id)


## Guarda como a luta acabou. Na fogueira, tudo volta ao que era no começo.
func record(battle: Battle) -> void:
	turns += battle.turn
	if battle.outcome != Battle.Outcome.VICTORY:
		is_lost = true
		return
	wins += 1
	progress.keep_from(battle)
	progress.catch_breath()
	if is_at_camp():
		_rest()


func _rest() -> void:
	progress.restore(_start)
	progress.recover(1.0)
