class_name BattleHero
extends Combatant
## Estado do herói durante a batalha.

var data: HeroBattleData
var magic: int
var gauge: int = 0
var is_defending: bool = false
var loses_next_turn: bool = false
## Turnos que restam para cada espírito em campo.
var summon_turns: Array[int] = []
var summon: SummonData


func _init(hero_data: HeroBattleData, life_multiplier: float = 1.0) -> void:
	super(hero_data.life * life_multiplier)
	data = hero_data
	magic = hero_data.magic


## Entra na luta com o que sobrou da anterior.
func enter_with(current_life: float, current_magic: int) -> void:
	life = clampf(current_life, 1.0, max_life)
	magic = clampi(current_magic, 0, data.magic)


func gauge_ratio() -> float:
	return float(gauge) / data.gauge.maximum if data.gauge != null else 0.0


func can_pay(skill: SkillData) -> bool:
	return magic >= skill.magic_cost and gauge >= skill.gauge_cost


func has_room_for(new_summon: SummonData) -> bool:
	return new_summon == null or summon_turns.size() < new_summon.limit


## Parte do dano que passa pelos espíritos em campo.
func summon_protection() -> float:
	return 1.0 - summon.absorption * summon_turns.size() if summon != null else 1.0
