extends GutTest

const SOUND: AudioStream = preload("res://assets/sons/batalha/golpe.wav")
const OTHER: AudioStream = preload("res://assets/sons/batalha/corte.wav")


func before_each() -> void:
	AudioBus._last_played.clear()
	watch_signals(AudioBus)


func test_effects_have_their_own_volume_control() -> void:
	assert_gt(AudioServer.get_bus_index(AudioBus.BUS), 0)


func test_the_same_sound_at_the_same_instant_plays_once() -> void:
	AudioBus.play(SOUND)
	AudioBus.play(SOUND)
	AudioBus.play(OTHER)
	assert_signal_emit_count(AudioBus, "played", 2)


func test_the_same_sound_plays_again_after_the_gap() -> void:
	AudioBus.play(SOUND)
	OS.delay_msec(AudioBus.REPEAT_GAP_MSEC + 10)
	AudioBus.play(SOUND)
	assert_signal_emit_count(AudioBus, "played", 2)
