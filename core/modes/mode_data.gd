class_name ModeData
extends Resource
## Modo de dificuldade. Um .tres por modo em data/modes/.

@export var id: StringName
@export var display_name: String
@export_multiline var description: String
@export var is_default: bool

@export_group("Balanceamento")
@export var enemy_life_multiplier: float
@export var enemy_damage_multiplier: float
## Vida extra ao tentar de novo depois de perder (0.2 = 20%).
@export var retry_life_bonus: float
@export var extra_boss_hits: int
@export var camp_heals_fully: bool
