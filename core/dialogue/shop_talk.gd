class_name ShopTalk
extends Resource
## O que o vendedor diz com a loja aberta. As frases soltas são uma por visita, em ordem.

@export_multiline var lines: Array[String] = []
@export_multiline var no_coins: String
@export_multiline var full_bag: String


func line_for_visit(visit: int) -> String:
	return lines[posmod(visit, lines.size())] if not lines.is_empty() else ""
