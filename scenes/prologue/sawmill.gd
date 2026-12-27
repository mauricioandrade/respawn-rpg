class_name Sawmill
extends PrologueScene
## Prólogo do Rael: serra uma tora, canta a cliente, serra outra. Toda resposta piora.

const NEXT_SCENE: String = "res://scenes/prologue/god_hall.tscn"
const WALK_SECONDS: float = 1.6
const DROP_HEIGHT: float = 1.6
const DROP_SECONDS: float = 0.3
const SHAKE := Vector3(0.0, -0.07, 0.0)

@export var intro: DialogueData
@export var client_arrives: DialogueData
@export var husband_arrives: DialogueData
## Uma por tora serrada.
@export var pick_up_lines: Array[ChoiceData] = []

## Trocável nos testes, para conferir o fim sem mudar de cena.
var leave: Callable = func() -> void: SceneRouter.go_to_scene(NEXT_SCENE)

@onready var _bench: ExaminePoint = $ExaminePoints/Bench
@onready var _logs: Node3D = $Logs
@onready var _client: Node3D = $Client
@onready var _husband: Node3D = $Husband
@onready var _meter: SawMeter = $SawMeter
@onready var _saw: AudioStreamPlayer = $Saw
@onready var _ending: AudioStreamPlayer = $Ending


func _ready() -> void:
	super()
	_flash.color = Color(0.0, 0.0, 0.0, 0.0)
	_play()


func _play() -> void:
	_bench.is_active = false
	await talk(intro)
	for i: int in pick_up_lines.size():
		await _saw_log(i)
		if i == 0:
			await _walk(_client, $ClientStop as Node3D)
			await talk(client_arrives)
		await ask(pick_up_lines[i])
	await _walk(_husband, $HusbandStop as Node3D)
	await talk(husband_arrives)
	await _end()


func _saw_log(index: int) -> void:
	_bench.is_active = true
	await _bench.used
	_bench.is_active = false
	hero.stop_and_face(_logs.global_position)
	if index > 0:
		_logs.get_child(index - 1).hide()
	var log_node: Node3D = _logs.get_child(index)
	log_node.show()
	if index > 0:
		await create_tween().tween_property(log_node, "position:y", 0.0, DROP_SECONDS).from(DROP_HEIGHT).finished
	var shake: Callable = _shake.bind(log_node)
	_meter.stroked.connect(shake)
	await _meter.run()
	_meter.stroked.disconnect(shake)
	var piece: Node3D = log_node.get_node("Piece")
	var fall: Tween = create_tween().set_parallel().set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
	fall.tween_property(piece, "position:y", ($PieceFloor as Node3D).position.y, DROP_SECONDS)
	fall.tween_property(piece, "rotation:z", -0.25, DROP_SECONDS)
	await fall.finished
	hero.resume()


func _shake(log_node: Node3D) -> void:
	_saw.play()
	var tween: Tween = create_tween()
	tween.tween_property(log_node, "position", SHAKE, 0.05)
	tween.tween_property(log_node, "position", Vector3.ZERO, 0.1)


func _walk(person: Node3D, place: Node3D) -> void:
	hero.stop_and_face(place.global_position)
	person.show()
	await create_tween().tween_property(person, "global_position", place.global_position, WALK_SECONDS).finished


## Nada aparece: a tela apaga antes, e o resto é só som.
func _end() -> void:
	hero.stop()
	await flash_to(1.0, 0.15)
	_ending.play()
	await _ending.finished
	leave.call()
