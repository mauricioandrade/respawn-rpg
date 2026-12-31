@tool
class_name Ambience
extends Node3D
## Luz e fundo de uma sala ou de uma luta. O fundo tem céu, neblina, lago, morros e castelo,
## e cada região tem o seu em scenes/world/backdrops/.

@export var backdrop: PackedScene = preload("res://scenes/world/backdrops/entardecer.tscn")


func _ready() -> void:
	add_child(backdrop.instantiate())
