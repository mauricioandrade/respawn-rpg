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

@export_group("No Ponto")
## Quanto muda o golpe com o botão apertado na hora certa (1.05 = 5% a mais).
@export var on_time_attack: float = 1.0
@export var on_time_defense: float = 1.0
## Janela do aperto em segundos, antes e depois do impacto.
@export var press_before: float
@export var press_after: float

@export_group("Chão")
@export var ground: FloorData
