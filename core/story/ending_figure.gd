class_name EndingFigure
extends Resource
## Personagem ou objeto que entra no cenário de um final.

@export var sheet: Texture2D
@export var columns: int = 1
@export var rows: int = 1
## Quadros que ele repete. Vazio: fica no primeiro.
@export var sequence: Array[int] = []
@export var seconds_per_frame: float = 0.5
@export var position: Vector3
## Pixels por unidade do mundo.
@export var pixels_per_unit: float = 24.0
## Linhas vazias embaixo dos pés, para ele não flutuar.
@export var foot: int
@export var is_flipped: bool
