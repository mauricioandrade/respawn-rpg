extends Node
## Toca os efeitos sonoros curtos e a música. Os dois continuam mesmo quando a cena troca ou o palco congela.

signal played(sound: AudioStream)

const BUS: StringName = &"Efeitos"
const MUSIC_BUS: StringName = &"Musica"
const SILENCE: float = -50.0
const VOICES: int = 24
## O mesmo som pedido duas vezes neste intervalo soaria só mais alto: toca uma vez.
const REPEAT_GAP_MSEC: int = 35
## Sorteio do tom, para golpes repetidos não soarem iguais.
const PITCH_SPREAD: float = 0.05

var music: AudioStream

var _player := AudioStreamPlayer.new()
var _music_player := AudioStreamPlayer.new()
var _fade: Tween
## Onde cada música estava quando parou.
var _paused_at: Dictionary[AudioStream, float] = {}
var _last_played: Dictionary[AudioStream, int] = {}


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	var voices := AudioStreamPolyphonic.new()
	voices.polyphony = VOICES
	_player.stream = voices
	_player.bus = BUS
	add_child(_player)
	_player.play()
	_music_player.bus = MUSIC_BUS
	add_child(_music_player)


## volume em decibéis. Avisos e menus tocam sempre no mesmo tom (varies = false).
func play(sound: AudioStream, volume: float = 0.0, varies: bool = true) -> void:
	var now: int = Time.get_ticks_msec()
	if now - _last_played.get(sound, -REPEAT_GAP_MSEC) < REPEAT_GAP_MSEC:
		return
	_last_played[sound] = now
	var pitch: float = randf_range(1.0 - PITCH_SPREAD, 1.0 + PITCH_SPREAD) if varies else 1.0
	(_player.get_stream_playback() as AudioStreamPlaybackPolyphonic).play_stream(sound, 0.0, volume, pitch)
	played.emit(sound)


## Se já é ela que está tocando, segue sem recomeçar.
## resumes: volta de onde parou, como a do mapa depois de uma luta.
func play_music(song: AudioStream, resumes: bool = false) -> void:
	if song == music:
		return
	_remember_place()
	music = song
	if _fade != null:
		_fade.kill()
	_music_player.stream = song
	_music_player.volume_db = 0.0
	_music_player.play(_paused_at.get(song, 0.0) if resumes else 0.0)


func stop_music(seconds: float) -> void:
	if music == null:
		return
	_remember_place()
	music = null
	_fade = create_tween()
	_fade.tween_property(_music_player, "volume_db", SILENCE, seconds)
	_fade.tween_callback(_music_player.stop)


func _remember_place() -> void:
	if music != null:
		_paused_at[music] = _music_player.get_playback_position()
