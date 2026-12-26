class_name CampfireMenu
extends PixelCanvas
## O que fazer na fogueira.

signal _closed(choice: Choice)

enum Choice { REST, SKILLS, LEAVE }

const ROWS: Array[String] = ["Descansar", "Habilidades", "Sair"]
const DETAILS: Array[String] = ["Recupera e salva.", "Troca o que leva para a luta.", "Segue viagem."]
const FUSION_READY: String = "Dá para criar uma nova!"

@onready var _list: RowList = $Panel/List
@onready var _details: Label = $Panel/Details


func _ready() -> void:
	super()
	hide()
	_list.pointed.connect(_on_pointed)
	_list.chosen.connect(_close)
	_list.cancelled.connect(_close.bind(Choice.LEAVE))


## Use com await: devolve o que o jogador escolheu.
func open(first: Choice = Choice.REST) -> Choice:
	_list.show_rows(ROWS, [true, true, true], first)
	show()
	return await _closed


func _on_pointed(index: int) -> void:
	var progress: HeroProgress = GameState.progress
	var has_fusion: bool = progress.open_fusions().any(progress.can_fuse)
	_details.text = FUSION_READY if index == Choice.SKILLS and has_fusion else DETAILS[index]


func _close(choice: Choice) -> void:
	hide()
	_closed.emit(choice)
