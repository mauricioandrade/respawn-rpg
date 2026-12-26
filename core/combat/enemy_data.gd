class_name EnemyData
extends Resource
## Ficha de um inimigo. Um .tres por inimigo em data/enemies/.

@export var id: StringName
@export var display_name: String
@export var is_boss: bool
## Folha de 6 quadros: 2 de guarda, 3 de ataque, 1 de dano.
@export var battle_sheet: Texture2D
@export var life: float
@export var attack: float
@export var defense: float
## Golpes em ordem, um por turno; no fim, recomeça.
@export var moves: Array[EnemyMoveData] = []

@export_group("Recompensa")
@export var level: int = 1
@export var experience: int
@export var coins: int
