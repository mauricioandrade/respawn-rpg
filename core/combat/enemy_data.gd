class_name EnemyData
extends Resource
## Ficha de um inimigo. Um .tres por inimigo em data/enemies/.

@export var id: StringName
@export var display_name: String
@export var is_boss: bool
@export var life: float
@export var attack: float
@export var defense: float
## Golpes em ordem, um por turno; no fim, recomeça.
@export var moves: Array[EnemyMoveData] = []
