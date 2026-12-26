class_name Vendor
extends Npc
## NPC que cumprimenta e abre a loja.

@export var point: ExaminePoint
@export var stock: Array[ItemData] = []
@export var speaker: SpeakerData


func _ready() -> void:
	super()
	point.used.connect(_on_used)


func _on_used() -> void:
	var room := owner as Room
	room.hero.stop()
	await (room.get_node("ShopUI") as ShopUI).open(stock, speaker)
	room.refresh_status()
	room.hero.resume()
	GameState.save()
