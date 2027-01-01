class_name CampfireMenu
extends PixelCanvas
## O que fazer na fogueira.

signal _closed(choice: Choice)

enum Choice { REST, SKILLS, TREE, KEEPSAKES, CREATURES, LEAVE }

const ROWS: Dictionary[Choice, String] = {
	Choice.REST: "Descansar",
	Choice.SKILLS: "Habilidades",
	Choice.TREE: "Árvore",
	Choice.KEEPSAKES: "Lembranças",
	Choice.CREATURES: "Criaturas",
	Choice.LEAVE: "Sair",
}
const DETAILS: Dictionary[Choice, String] = {
	Choice.REST: "Recupera e salva.",
	Choice.SKILLS: "Troca o que leva para a luta.",
	Choice.TREE: "Melhora o que ele já sabe.",
	Choice.KEEPSAKES: "Troca a lembrança da Terra.",
	Choice.CREATURES: "O que já se sabe de cada uma.",
	Choice.LEAVE: "Segue viagem.",
}
const FUSION_READY: String = "Dá para criar uma nova!"
const NODE_READY: String = "Dá para acender um nó!"
const KEEPSAKE_READY: String = "Dá para levar uma lembrança!"

# O que cada linha faz: quem não tem árvore fica sem a dela.
var _choices: Array[Choice] = []

@onready var _list: RowList = $Panel/List
@onready var _details: Label = $Panel/Details


func _ready() -> void:
	super()
	hide()
	_list.pointed.connect(_on_pointed)
	_list.chosen.connect(func(index: int) -> void: _close(_choices[index]))
	_list.cancelled.connect(_close.bind(Choice.LEAVE))


## Use com await: devolve o que o jogador escolheu.
func open(first: Choice = Choice.REST) -> Choice:
	_choices.assign(ROWS.keys())
	if GameState.progress.tree.branches().is_empty():
		_choices.erase(Choice.TREE)
	var texts: Array[String] = []
	texts.assign(_choices.map(func(choice: Choice) -> String: return ROWS[choice]))
	var enabled: Array[bool] = []
	enabled.resize(texts.size())
	enabled.fill(true)
	_list.show_rows(texts, enabled, _choices.find(first))
	show()
	return await _closed


func _on_pointed(index: int) -> void:
	var progress: HeroProgress = GameState.progress
	var has_fusion: bool = progress.open_fusions().any(progress.can_fuse)
	var choice: Choice = _choices[index]
	_details.text = DETAILS[choice]
	if choice == Choice.SKILLS and has_fusion:
		_details.text = FUSION_READY
	elif choice == Choice.TREE and progress.tree.can_light_any():
		_details.text = NODE_READY
	elif choice == Choice.KEEPSAKES and progress.keepsake == null and not GameState.open_keepsakes().is_empty():
		_details.text = KEEPSAKE_READY


func _close(choice: Choice) -> void:
	hide()
	_closed.emit(choice)
