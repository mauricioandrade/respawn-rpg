class_name SkillData
extends Resource
## Habilidade ou ataque. Um .tres por habilidade em data/skills/.

@export var id: StringName
@export var display_name: String
@export_multiline var description: String
## Cor do efeito na tela de batalha.
@export var effect_color: Color = Color.WHITE

@export_group("Custo")
@export var magic_cost: int
@export var gauge_cost: int

@export_group("Dano")
## Com poder 0, a habilidade não precisa de alvo.
@export var power: float
## Poder somado conforme a vida que falta ao alvo.
@export var missing_life_power: float

@export_group("Estado")
@export var applied_status: StringName
## Estado que o golpe consome para multiplicar o dano.
@export var consumed_status: StringName
@export var consumed_multiplier: float = 1.0

@export_group("Efeito no herói")
@export var gauge_gain: int
@export var empties_gauge: bool
@export var magic_restored: int
@export var summon: SummonData


func needs_target() -> bool:
	return power > 0.0
