class_name WeaponPathData
extends Resource
## Um caminho da forja para a arma de um herói. Um .tres por caminho em data/forge/.

@export var id: StringName
@export var display_name: String
@export var style: WeaponStyleData
## Cada nível prende a alma de um chefe na arma?
@export var needs_souls: bool = false
## Um por forja, em ordem.
@export var levels: Array[WeaponData] = []
## Os mesmos níveis depois da têmpera, com o preço menor.
@export var tempered: Array[WeaponData] = []
@export_group("Arte")
## A arma sozinha, na forja.
@export var icon: Texture2D
## O herói com ela na mão. Vazio: ele continua com o desenho de sempre.
@export var walk_sheet: Texture2D
@export var battle_sheet: Texture2D


## A arma neste nível. null no nível 0: ainda não foi forjada.
func at(level: int, is_tempered: bool) -> WeaponData:
	if level <= 0:
		return null
	return (tempered if is_tempered else levels)[level - 1]
