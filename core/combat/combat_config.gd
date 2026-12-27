class_name CombatConfig
extends Resource
## Números de balanceamento do combate. Os valores ficam em data/combat_config.tres.

@export_group("Dano")
@export var minimum_damage: float
@export var min_variation: float
@export var max_variation: float

@export_group("Turno")
@export var actions_per_turn: int
## Quanto do dano passa quando o herói defende (0.45 = 45%).
@export var defend_multiplier: float

@export_group("Chão")
@export var ground: FloorData
