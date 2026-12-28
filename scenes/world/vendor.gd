class_name Vendor
extends Npc
## NPC que abre a loja. Na primeira vez em cada filial, antes ele conta uma parte da história dele.

@export var point: ExaminePoint
@export var stock: Array[ItemData] = []
@export var speaker: SpeakerData
@export var talk: ShopTalk
@export var story: DialogueData
## Marca no progresso que esta parte já foi contada.
@export var story_id: StringName


func _ready() -> void:
	super()
	point.used.connect(_on_used)


func _on_used() -> void:
	var room := owner as Room
	if story != null and not GameState.progress.is_cleared(story_id):
		await room.talk(story)
		GameState.progress.clear(story_id)
	room.hero.stop()
	await (room.get_node("ShopUI") as ShopUI).open(stock, speaker, talk)
	room.refresh_status()
	room.hero.resume()
	GameState.save()
