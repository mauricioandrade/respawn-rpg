extends Node
## Toca os efeitos sonoros curtos. Os sons continuam mesmo quando a cena troca ou o palco congela.

signal played(sound: AudioStream)

const BUS: StringName = &"Efeitos"
const VOICES: int = 24
## O mesmo som pedido duas vezes neste intervalo soaria só mais alto: toca uma vez.
const REPEAT_GAP_MSEC: int = 35
## Sorteio do tom, para golpes repetidos não soarem iguais.
const PITCH_SPREAD: float = 0.05

var _player := AudioStreamPlayer.new()
var _last_played: Dictionary[AudioStream, int] = {}


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	var voices := AudioStreamPolyphonic.new()
	voices.polyphony = VOICES
	_player.stream = voices
	_player.bus = BUS
	add_child(_player)
	_player.play()


## volume em decibéis. Avisos e menus tocam sempre no mesmo tom (varies = false).
func play(sound: AudioStream, volume: float = 0.0, varies: bool = true) -> void:
	var now: int = Time.get_ticks_msec()
	if now - _last_played.get(sound, -REPEAT_GAP_MSEC) < REPEAT_GAP_MSEC:
		return
	_last_played[sound] = now
	var pitch: float = randf_range(1.0 - PITCH_SPREAD, 1.0 + PITCH_SPREAD) if varies else 1.0
	(_player.get_stream_playback() as AudioStreamPlaybackPolyphonic).play_stream(sound, 0.0, volume, pitch)
	played.emit(sound)
