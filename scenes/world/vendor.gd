class_name Vendor
extends Npc
## NPC que abre a loja. Na primeira vez em cada filial, antes ele conta uma parte da história dele.
## Quando o herói chega perto, ele abre o casaco e mostra a mercadoria.

const SHOP_MUSIC: AudioStream = preload("res://assets/musica/loja.ogg")
const BREATH: Array[int] = [0, 1]
const BLINK: int = 2
const OPENING: int = 3
const SHOWING: Array[int] = [4, 5]
const BREATH_SECONDS: float = 0.6
const BLINK_EVERY: float = 4.0
const BLINK_SECONDS: float = 0.15
const OPENING_SECONDS: float = 0.16

@export var point: ExaminePoint
## Distância em que ele percebe o freguês.
@export var notice_radius: float = 4.5
@export var stock: ShopStock
@export var speaker: SpeakerData
@export var talk: ShopTalk
@export var story: DialogueData
## Marca no progresso que esta parte já foi contada.
@export var story_id: StringName

var _is_showing: bool = false


func _ready() -> void:
	super()
	point.used.connect(_on_used)


func _process(delta: float) -> void:
	# Nos finais ele é só cenário: não tem sala nem freguês.
	var room := owner as Room
	var is_near: bool = room != null and room.hero.global_position.distance_to(global_position) <= notice_radius
	if is_near != _is_showing:
		_is_showing = is_near
		_time = 0.0
	_time += delta
	_sprite.frame = _pose()


func _pose() -> int:
	var breath: int = int(_time / BREATH_SECONDS) % 2
	# A partir do primeiro movimento, abrir e fechar passam pelo mesmo quadro.
	if _time < OPENING_SECONDS:
		return OPENING
	if _is_showing:
		return SHOWING[breath]
	return BLINK if fmod(_time, BLINK_EVERY) > BLINK_EVERY - BLINK_SECONDS else BREATH[breath]


func _on_used() -> void:
	var room := owner as Room
	if story != null and not GameState.progress.is_cleared(story_id):
		await room.talk(story)
		GameState.progress.clear(story_id)
	room.hero.stop()
	var status: MapStatus = room.get_node("MapStatus")
	status.hide()
	AudioBus.cross_music(SHOP_MUSIC)
	await (room.get_node("ShopUI") as ShopUI).open(stock, speaker, talk)
	AudioBus.cross_music(room.music, true)
	room.refresh_status()
	status.show()
	room.hero.resume()
	GameState.save()
