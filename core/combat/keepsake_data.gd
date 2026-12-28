class_name KeepsakeData
extends Resource
## Lembrança da Terra: o herói leva uma por vez, e ela vale em todas as lutas.
## Um .tres por lembrança em data/keepsakes/.

@export var id: StringName
## De quem ela é. Este herói acha a dele na campanha, e zerar com ele a libera para os outros.
@export var owner: StringName
@export var display_name: String
@export var description: String
@export var icon: Texture2D
## Como ela fica depois de cada costura do vendedor, em ordem. Só muda a descrição e os efeitos.
@export var stitched: Array[KeepsakeData] = []

@export_group("Atributos")
@export var life_multiplier: float = 1.0
## Magia que volta no começo de cada turno, a partir do segundo.
@export var magic_per_turn: int = 0

@export_group("Golpes dele")
@export var hit_multiplier: float = 1.0
## Vale só contra quem está com esta parte da vida ou menos.
@export var wounded_multiplier: float = 1.0
@export var wounded_below: float = 0.5
## Quanto ele bate a mais quando a vida está no fim. Cresce junto com a vida que falta.
@export var missing_life_bonus: float = 0.0

@export_group("Proteção")
@export var taken_multiplier: float = 1.0
## Quanto do que a defesa deixaria passar ainda passa.
@export var defend_multiplier: float = 1.0
@export var ailment_turns_cut: int = 0
@export var item_multiplier: float = 1.0

@export_group("Primeira magia")
## A primeira habilidade que gasta magia sai de graça. Não vale para a que gasta a magia toda.
@export var frees_first_magic: bool = false
## O que aparece no herói enquanto a vantagem não foi usada.
@export var first_magic_status: StringName


## Ela mesma depois de tantas costuras.
func after_stitches(count: int) -> KeepsakeData:
	return self if count <= 0 or stitched.is_empty() else stitched[mini(count, stitched.size()) - 1]
