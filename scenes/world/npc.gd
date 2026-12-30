class_name Npc
extends StaticBody3D
## Personagem parado no mapa, com uma folha de quadros em uma linha.

@export var sheet: Texture2D
@export var frame_count: int = 2
## Ordem em que os quadros aparecem. Vazio: um depois do outro.
@export var sequence: Array[int] = []
@export var seconds_per_frame: float = 0.5
@export var looks_left: bool = false

var _time: float = 0.0

@onready var _sprite: Sprite3D = $Sprite3D


func _ready() -> void:
	_sprite.texture = sheet
	_sprite.hframes = frame_count
	_sprite.flip_h = looks_left


## Nos finais ele é só cenário: sem sala, não há ninguém para ver.
func sees_hero(radius: float) -> bool:
	var room := owner as Room
	return room != null and room.hero.global_position.distance_to(global_position) <= radius


func _process(delta: float) -> void:
	_time += delta
	var step: int = int(_time / seconds_per_frame)
	_sprite.frame = step % frame_count if sequence.is_empty() else sequence[step % sequence.size()]
