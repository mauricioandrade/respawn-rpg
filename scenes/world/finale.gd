class_name Finale
extends Node3D
## O que acontece no trono depois do último chefe: quem estava nele aparece, e o Deus oferece a escolha do final.
## Os filhos deste nó só existem depois da vitória.

const ENDING: String = "res://scenes/endings/ending.tscn"
const GIFT_SOUND: AudioStream = preload("res://assets/sons/mundo/aprende.wav")
const GIFT_SECONDS: float = 0.9
const THING_SECONDS: float = 0.45
const HAND: Vector3 = Vector3(0.0, 1.6, 0.0)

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

@export_group("O que ficou no caminho")
## Os lugares escondidos. Só quem abriu todos tem o que devolver.
@export var places: Array[HiddenPlaceData] = []
## Onde cada coisa fica depois de entregue, na ordem de places.
@export var things: Node3D
@export var things_talk: DialogueData
@export var things_id: StringName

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
	for i: int in places.size():
		_thing(i).texture = places[i].thing
		_thing(i).visible = GameState.progress.is_cleared(things_id)


func _on_closing_ended() -> void:
	await _deliver_gift()
	await _give_things_back()
	_choose()


func _on_used() -> void:
	await _deliver_gift()
	await _give_things_back()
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
	gift.global_position = room.hero.global_position + HAND
	gift.show()
	AudioBus.play(GIFT_SOUND, 0.0, false)
	await create_tween().set_trans(Tween.TRANS_SINE).tween_property(gift, "global_position", place, GIFT_SECONDS).finished
	await room.talk(gift_talk)
	progress.clear(gift_id)
	GameState.save()


func _give_things_back() -> void:
	var progress: HeroProgress = GameState.progress
	if progress.is_cleared(things_id) or HiddenPlaceData.found_among(places, progress) < places.size():
		return
	var room := owner as Room
	room.hero.stop()
	for i: int in places.size():
		var thing: Sprite3D = _thing(i)
		var place: Vector3 = thing.global_position
		thing.global_position = room.hero.global_position + HAND
		thing.show()
		AudioBus.play(GIFT_SOUND, 0.0, false)
		var tween: Tween = create_tween().set_trans(Tween.TRANS_SINE)
		await tween.tween_property(thing, "global_position", place, THING_SECONDS).finished
	await room.talk(things_talk)
	progress.clear(things_id)
	GameState.save()


func _thing(index: int) -> Sprite3D:
	return things.get_child(index)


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
