class_name SmithTalk
extends Resource
## O que o ferreiro diz com a forja aberta.

## Uma por nível da arma, em ordem.
@export var forged: Array[String] = []
@export var tempered: String
@export var switched: String
@export var no_material: String
## Têmpera e troca longe da forja do castelo.
@export var only_castle: String
