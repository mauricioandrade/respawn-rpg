extends Node
## Toca os efeitos sonoros curtos, a música e o som de fundo do lugar. Todos continuam mesmo quando a cena troca ou o palco congela.

signal played(sound: AudioStream)

const BUS: StringName = &"Efeitos"
const MUSIC_BUS: StringName = &"Musica"
const AMBIENCE_BUS: StringName = &"Ambiente"
const SILENCE: float = -50.0
const VOICES: int = 24
## O mesmo som pedido duas vezes neste intervalo soaria só mais alto: toca uma vez.
const REPEAT_GAP_MSEC: int = 35
## Passagem entre duas versões da mesma música.
const CROSSFADE: float = 0.7
## O som do lugar entra e sai devagar.
const AMBIENCE_FADE: float = 0.8
## Sorteio do tom, para golpes repetidos não soarem iguais.
const PITCH_SPREAD: float = 0.05

var music: AudioStream
var ambience: AudioStream

var _player := AudioStreamPlayer.new()
var _music_player := AudioStreamPlayer.new()
var _fade: Tween
var _ambience_player := AudioStreamPlayer.new()
var _ambience_fade: Tween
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
	_ambience_player.bus = AMBIENCE_BUS
	add_child(_ambience_player)


## volume em decibéis. Avisos e menus tocam sempre no mesmo tom (varies = false).
## pitch: 2.0 é uma oitava acima.
func play(sound: AudioStream, volume: float = 0.0, varies: bool = true, pitch: float = 1.0) -> void:
	var now: int = Time.get_ticks_msec()
	if now - _last_played.get(sound, -REPEAT_GAP_MSEC) < REPEAT_GAP_MSEC:
		return
	_last_played[sound] = now
	var spread: float = randf_range(1.0 - PITCH_SPREAD, 1.0 + PITCH_SPREAD) if varies else 1.0
	(_player.get_stream_playback() as AudioStreamPlaybackPolyphonic).play_stream(sound, 0.0, volume, pitch * spread)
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
	if _fade != null:
		_fade.kill()
	_fade = create_tween()
	_fade.tween_property(_music_player, "volume_db", SILENCE, seconds)
	_fade.tween_callback(_music_player.stop)


## Passa para outra versão da mesma música, no mesmo ponto em que ela está.
func change_music(song: AudioStream) -> void:
	if song == music:
		return
	if music == null or not _music_player.playing:
		play_music(song)
		return
	_cross_to(song, _music_player.get_playback_position() + AudioServer.get_time_since_last_mix())


## Troca de música sem corte, como ao entrar e sair da loja. resumes: volta de onde parou.
func cross_music(song: AudioStream, resumes: bool = false) -> void:
	if song == music:
		return
	if music == null or not _music_player.playing:
		play_music(song, resumes)
		return
	_remember_place()
	_cross_to(song, _paused_at.get(song, 0.0) if resumes else 0.0)


func _cross_to(song: AudioStream, place: float) -> void:
	var old: AudioStreamPlayer = _music_player
	if _fade != null:
		_fade.kill()
	music = song
	_music_player = AudioStreamPlayer.new()
	_music_player.bus = MUSIC_BUS
	_music_player.stream = song
	_music_player.volume_db = SILENCE
	add_child(_music_player)
	_music_player.play(place)
	_fade = create_tween()
	_fade.tween_method(_set_level.bind(_music_player), 0.0, 1.0, CROSSFADE)
	var leaving: Tween = old.create_tween()
	leaving.tween_method(_set_level.bind(old), db_to_linear(old.volume_db), 0.0, CROSSFADE)
	leaving.tween_callback(old.queue_free)


func _set_level(level: float, player: AudioStreamPlayer) -> void:
	player.volume_db = linear_to_db(level)


## O mesmo lugar segue sem recomeçar, mesmo se já estava sumindo na troca de sala.
func play_ambience(sound: AudioStream) -> void:
	if sound == null:
		stop_ambience()
		return
	ambience = sound
	if _ambience_player.stream != sound or not _ambience_player.playing:
		_ambience_player.stream = sound
		_ambience_player.volume_db = SILENCE
		_ambience_player.play()
	_fade_ambience(0.0)


func stop_ambience() -> void:
	ambience = null
	if _ambience_player.playing:
		_fade_ambience(SILENCE).tween_callback(_ambience_player.stop)


func _fade_ambience(volume: float) -> Tween:
	if _ambience_fade != null:
		_ambience_fade.kill()
	_ambience_fade = create_tween()
	# Em volume linear: em decibéis, quase toda a subida ficaria muda.
	_ambience_fade.tween_method(
		_set_level.bind(_ambience_player), db_to_linear(_ambience_player.volume_db), db_to_linear(volume), AMBIENCE_FADE
	)
	return _ambience_fade


func _remember_place() -> void:
	if music != null:
		_paused_at[music] = _music_player.get_playback_position()
