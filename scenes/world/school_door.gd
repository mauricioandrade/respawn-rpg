class_name SchoolDoor
extends RouteGate
## Passagem trancada (porta, cerca ou cortina de areia) que três heróis sabem abrir, cada um com a sua habilidade de mapa.

@export var ways: Array[DoorWay] = []

var _way: DoorWay
var _opening: DoorOpening


func _ready() -> void:
	var known: StringName = GameState.hero_or_default().map_ability
	for way: DoorWay in ways:
		if way.ability == known:
			_way = way
			ability = way.ability
			action = way.action
	_opening = DoorOpening.new(_way, $Door, self, $Sound, $Creak)
	super()


func _play_opening() -> void:
	await _opening.play()


func _show_open() -> void:
	_opening.show_open()
