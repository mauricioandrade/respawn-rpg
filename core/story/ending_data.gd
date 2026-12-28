class_name EndingData
extends Resource
## Um final: o cenário emprestado, quem aparece nele e a conversa. Um .tres por final em data/endings/.

@export var id: StringName
## Vai no cartão de fim.
@export var title: String
@export_multiline var summary: String
## Cena de prólogo ou sala que serve de cenário. Só o cenário dela é usado.
@export_file("*.tscn") var stage: String
@export var dialogue: DialogueData
## Outra cena deste mesmo final, depois de um clarão.
@export var next: EndingData

@export_group("Herói")
@export var shows_hero: bool = true
@export var wears_earth_clothes: bool = false
@export var hero_position: Vector3
@export var facing: Facing.Direction = Facing.Direction.DOWN

@export_group("Cenário")
## Quadro de peças que o cenário já tem, como o relógio e a lousa. Chave: caminho dentro da cena.
@export var prop_frames: Dictionary[String, int] = {}
@export var figures: Array[EndingFigure] = []
