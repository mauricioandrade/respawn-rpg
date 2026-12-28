class_name AchievementFacts
extends RefCounted
## O que se sabe do jogador na hora de conferir as conquistas.

var cleared: Array[StringName] = []
var endings: EndingRecord
var record: AchievementRecord
var heroes_to_finish: Array[StringName] = []
## Só logo depois de uma luta.
var battle: BattleReport
## Só na hora em que um final é visto.
var finished_mode: StringName


func _init(known_endings: EndingRecord, known_record: AchievementRecord, heroes: Array[StringName]) -> void:
	endings = known_endings
	record = known_record
	heroes_to_finish = heroes
