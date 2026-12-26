class_name MatchMeter
extends PixelCanvas
## Placar da partida do Daniel e a raiva dele, que só sobe.

const FULL_RAGE: float = 100.0

@export var seconds_per_death: float = 0.55
@export var rage_per_second: float = 14.0

## Até onde a raiva sobe sozinha. A cena muda conforme a história anda.
var rage_limit: float = 60.0
var rage: float = 0.0
var enemy_kills: int = 0

var _clock: float = 0.0

@onready var _score: Label = $Panel/Score
@onready var _bar: ColorRect = $Panel/RageBack/Rage
@onready var _bar_width: float = ($Panel/RageBack as ColorRect).size.x - 2.0
@onready var _ending: ColorRect = $Ending
@onready var _ending_text: Label = $Ending/Text


func _ready() -> void:
	super()
	set_process(false)


func start() -> void:
	set_process(true)
	show()


func calm_to(value: float) -> void:
	rage = value
	rage_limit = value


func show_ending(text: String) -> void:
	set_process(false)
	_ending_text.text = text
	_ending.show()


func _process(delta: float) -> void:
	_clock += delta
	if _clock >= seconds_per_death:
		_clock -= seconds_per_death
		enemy_kills += 1
	rage = move_toward(rage, rage_limit, rage_per_second * delta)
	_score.text = "2 x %d" % enemy_kills
	_bar.size.x = roundf(_bar_width * rage / FULL_RAGE)
