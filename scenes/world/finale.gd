class_name Finale
extends Node3D
## O que acontece no trono depois do último chefe: quem estava nele aparece, e o Deus oferece a escolha do final.
## Os filhos deste nó só existem depois da vitória.

const ENDING: String = "res://scenes/endings/ending.tscn"

@export var encounter_id: StringName
## Falar com o Deus de novo, para quem saiu sem escolher ou quer ver o outro final.
@export var point: ExaminePoint
@export var greeting: DialogueData
## O id de cada resposta é o do final. Sem id, ele ainda está pensando.
@export var choice: ChoiceData
@export var choice_ui: ChoiceUI

## Trocável nos testes, para conferir a escolha sem mudar de cena.
var leave: Callable = SceneRouter.go_to_scene.bind(ENDING)


func _ready() -> void:
	point.is_active = GameState.progress.is_cleared(encounter_id)
	if not point.is_active:
		for part: Node in get_children():
			part.queue_free()
		return
	point.used.connect(_on_used)
	(owner as Room).closing_ended.connect(_choose)


func _on_used() -> void:
	await (owner as Room).talk(greeting)
	_choose()


func _choose() -> void:
	var room := owner as Room
	room.hero.stop()
	var option: ChoiceOption = await choice_ui.ask(choice)
	await room.talk(option.reply)
	if option.id == &"":
		return
	room.hero.stop()
	GameState.choose_ending(option.id)
	leave.call()
