class_name BestiaryRecord
extends RefCounted
## O que o jogador já sabe de cada inimigo. É do jogador, e não de uma campanha.

const VERSION: int = 1

# Em ordem: o último é o mais recente.
var _met: Array[StringName] = []
var _defeated: Array[StringName] = []
var _moves: Dictionary[StringName, Array] = {}


## Volta o registro de um JSON. O que não fizer sentido fica de fora.
static func from_dictionary(content: Dictionary) -> BestiaryRecord:
	var record := BestiaryRecord.new()
	for id: StringName in _names(content.get("met")):
		record.meet(id)
	for id: StringName in _names(content.get("defeated")):
		record.defeat(id)
	var moves: Variant = content.get("moves")
	if moves is Dictionary:
		for enemy: Variant in moves:
			if enemy is String:
				for move: StringName in _names(moves[enemy]):
					record.see_move(StringName(enemy), move)
	return record


static func _names(content: Variant) -> Array[StringName]:
	var names: Array[StringName] = []
	if content is Array:
		for name: Variant in content:
			if name is String:
				names.append(StringName(name))
	return names


func to_dictionary() -> Dictionary:
	return {"version": VERSION, "met": _met, "defeated": _defeated, "moves": _moves}


func meet(enemy: StringName) -> void:
	_met.erase(enemy)
	_met.append(enemy)


func defeat(enemy: StringName) -> void:
	if not has_met(enemy):
		meet(enemy)
	_defeated.erase(enemy)
	_defeated.append(enemy)


func see_move(enemy: StringName, move: StringName) -> void:
	var seen: Array = _moves.get_or_add(enemy, [])
	if move not in seen:
		seen.append(move)


func has_met(enemy: StringName) -> bool:
	return enemy in _met


func has_defeated(enemy: StringName) -> bool:
	return enemy in _defeated


func has_seen_move(enemy: StringName, move: StringName) -> bool:
	return move in _moves.get(enemy, [])


## O mais recente destes que já foi vencido. Vazio: nenhum.
func last_defeated(enemies: Array[StringName]) -> StringName:
	return _last_of(_defeated, enemies)


func last_met(enemies: Array[StringName]) -> StringName:
	return _last_of(_met, enemies)


func add_battle(report: BattleReport) -> void:
	for enemy: StringName in report.enemy_ids:
		meet(enemy)
		if report.outcome == Battle.Outcome.VICTORY:
			defeat(enemy)
	for enemy: StringName in report.moves_used:
		for move: StringName in report.moves_used[enemy]:
			see_move(enemy, move)


func _last_of(known: Array[StringName], enemies: Array[StringName]) -> StringName:
	for i: int in range(known.size() - 1, -1, -1):
		if known[i] in enemies:
			return known[i]
	return &""
