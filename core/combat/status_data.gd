class_name StatusData
extends Resource
## Aparência de um estado. Um .tres por estado em data/status/, com o nome igual ao id.

@export var id: StringName
@export var display_name: String
@export var color: Color = Color.WHITE
## Para os males do herói: o que muda enquanto dura. Aparece quando pega.
@export var hint: String
## Cor que o corpo ganha enquanto o estado dura.
@export var tint: Color = Color.WHITE
## Desenho que se repete em volta de quem está com o estado.
@export var loop: EffectStep

## Toca quando o estado tira vida no fim do turno.
@export var hurt_effect: EffectData

@export_group("Castigo")
## Para maldições que castigam quem bate.
@export var punish_message: String
@export var punish_effect: EffectData
