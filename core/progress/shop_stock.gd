class_name ShopStock
extends Resource
## O que uma filial vende. Um .tres por loja em data/shops/.

@export var items: Array[ItemData] = []
@export var meals: Array[MealData] = []
@export var gear: Array[GearData] = []
## Melhora a lembrança que o herói está levando?
@export var stitches: bool = false
