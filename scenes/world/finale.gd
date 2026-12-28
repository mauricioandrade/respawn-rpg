class_name Finale
extends Node3D
## O que acontece no trono depois do último chefe: quem estava nele aparece, e o Deus oferece a escolha do final.
## Os filhos deste nó só existem depois da vitória.

const ENDING: String = "res://scenes/endings/ending.tscn"
const GIFT_SOUND: AudioStream = preload("res://assets/sons/mundo/aprende.wav")
const GIFT_SECONDS: float = 0.9

@export var encounter_id: StringName
## Falar com o Deus de novo, para quem saiu sem escolher ou quer ver o outro final.
@export var point: ExaminePoint
@export var greeting: DialogueData
## O id de cada resposta é o do final. Sem id, ele ainda está pensando.
@export var choice: ChoiceData
@export var choice_ui: ChoiceUI

@export_group("Encomenda")
## O que o herói entrega a quem estava no trono, se aceitou a encomenda antes.
@export var gift: Sprite3D
@export var gift_talk: DialogueData
@export var gift_id: StringName
## Marca de que ele aceitou a encomenda.
@export var gift_source: StringName

## Trocável nos testes, para conferir a escolha sem mudar de cena.
var leave: Callable = SceneRouter.go_to_scene.bind(ENDING)


func _ready() -> void:
	point.is_active = GameState.progress.is_cleared(encounter_id)
	if not point.is_active:
		for part: Node in get_children():
			part.queue_free()
		return
	point.used.connect(_on_used)
	(owner as Room).closing_ended.connect(_on_closing_ended)
	gift.visible = GameState.progress.is_cleared(gift_id)


func _on_closing_ended() -> void:
	await _deliver_gift()
	_choose()


func _on_used() -> void:
	await _deliver_gift()
	await (owner as Room).talk(greeting)
	_choose()


# A encomenda sai da mão do herói e chega ao lugar dela na cena.
func _deliver_gift() -> void:
	var progress: HeroProgress = GameState.progress
	if not progress.is_cleared(gift_source) or progress.is_cleared(gift_id):
		return
	var room := owner as Room
	room.hero.stop()
	var place: Vector3 = gift.global_position
	gift.global_position = room.hero.global_position + Vector3.UP * 1.6
	gift.show()
	AudioBus.play(GIFT_SOUND, 0.0, false)
	await create_tween().set_trans(Tween.TRANS_SINE).tween_property(gift, "global_position", place, GIFT_SECONDS).finished
	await room.talk(gift_talk)
	progress.clear(gift_id)
	GameState.save()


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
