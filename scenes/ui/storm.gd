class_name Storm
extends Node3D
## Tempestade atrás da tela de título: nuvens que passam, raios de tempos em tempos e o trovão que chega depois.
## O clarão sobe uma vez só e some devagar, sem piscar, por causa de quem é sensível à luz.

signal struck

const FIRST_STRIKE: float = 2.5
const FADE_SECONDS: float = 1.1
const CLOUD_SPEED: float = 0.004
const CLOUD_GLOW: float = 0.85
const BACK_LIGHT := Vector2(1.3, 3.7)
const AMBIENT := Vector2(0.62, 1.12)
## O raio some antes do clarão das nuvens.
const BOLT_FADE: float = 1.6

@export var rain: AudioStream
@export var thunders: Array[AudioStream] = []
## Segundos entre um raio e o próximo.
@export var interval := Vector2(5.0, 9.0)
## Quanto o trovão demora para chegar.
@export var thunder_delay := Vector2(0.5, 1.6)

## Trocável nos testes, para o sorteio ser sempre o mesmo.
var rng := RandomNumberGenerator.new()

var _flash: float = 0.0
var _until_strike: float = FIRST_STRIKE
var _until_thunder: float = INF
var _last_bolt: int = -1

@onready var _environment: Environment = ($WorldEnvironment as WorldEnvironment).environment
@onready var _back_light: DirectionalLight3D = $BackLight
@onready var _clouds: StandardMaterial3D = _material_of($Sky)
@onready var _lit_clouds: StandardMaterial3D = _material_of($LitSky)
@onready var _bolts: Array[Node] = $Bolts.get_children()
@onready var _thunder: AudioStreamPlayer = $Thunder


func _ready() -> void:
	AudioBus.play_ambience(rain)
	_show_flash()


func _exit_tree() -> void:
	AudioBus.stop_ambience()


func _process(delta: float) -> void:
	for clouds: StandardMaterial3D in [_clouds, _lit_clouds]:
		clouds.uv1_offset.x = fposmod(clouds.uv1_offset.x + delta * CLOUD_SPEED, 1.0)
	_flash = maxf(0.0, _flash - delta / FADE_SECONDS)
	_until_strike -= delta
	if _until_strike <= 0.0:
		_strike()
	_until_thunder -= delta
	if _until_thunder <= 0.0:
		_until_thunder = INF
		_thunder.stream = thunders[rng.randi_range(0, thunders.size() - 1)]
		_thunder.play()
	_show_flash()


## Nunca cai duas vezes seguidas no mesmo lugar.
func _strike() -> void:
	_last_bolt = posmod(_last_bolt + rng.randi_range(1, _bolts.size() - 1), _bolts.size())
	for i: int in _bolts.size():
		(_bolts[i] as Node3D).visible = i == _last_bolt
	_flash = 1.0
	_until_strike = rng.randf_range(interval.x, interval.y)
	_until_thunder = rng.randf_range(thunder_delay.x, thunder_delay.y)
	struck.emit()


func _show_flash() -> void:
	_back_light.light_energy = lerpf(BACK_LIGHT.x, BACK_LIGHT.y, _flash)
	_environment.ambient_light_energy = lerpf(AMBIENT.x, AMBIENT.y, _flash)
	_lit_clouds.albedo_color.a = _flash * CLOUD_GLOW
	for bolt: Node in _bolts:
		_material_of(bolt).albedo_color.a = clampf(1.0 - (1.0 - _flash) * BOLT_FADE, 0.0, 1.0)


func _material_of(node: Node) -> StandardMaterial3D:
	return (node as MeshInstance3D).mesh.surface_get_material(0)
