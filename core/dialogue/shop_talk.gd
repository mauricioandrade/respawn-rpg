class_name ShopTalk
extends Resource
## O que o vendedor diz com a loja aberta. {nome} vira o nome do herói.

const NAME: String = "nome"

## Só na primeira visita da campanha. Chave: id do herói.
@export var first_greetings: Dictionary[StringName, String] = {}
## Depois, uma saudação e uma frase solta por vez, em ordem.
@export var greetings: Array[String] = []
@export var lines: Array[String] = []
@export var thanks: Array[String] = []
@export_multiline var stitch_thanks: String
@export_multiline var no_coins: String
@export_multiline var full_bag: String


func line_for_visit(visit: int, hero_id: StringName, hero_name: String) -> String:
	if visit == 0 and hero_id in first_greetings:
		return first_greetings[hero_id]
	var turn: int = maxi(0, visit - 1)
	var list: Array[String] = greetings if turn % 2 == 0 else lines
	@warning_ignore("integer_division")
	return _pick(list, turn / 2, hero_name)


func thanks_for(purchase: int, hero_name: String) -> String:
	return _pick(thanks, purchase, hero_name)


func _pick(list: Array[String], index: int, hero_name: String) -> String:
	return list[index % list.size()].format({NAME: hero_name}) if not list.is_empty() else ""
