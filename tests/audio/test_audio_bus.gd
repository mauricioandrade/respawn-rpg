extends GutTest

const SOUND: AudioStream = preload("res://assets/sons/batalha/golpe.tres")
const OTHER: AudioStream = preload("res://assets/sons/batalha/corte.tres")
const FOLDER: String = "res://assets/sons/batalha/"

const BATTLE_SONG: AudioStream = preload("res://assets/musica/batalha_1.ogg")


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


func test_asking_for_the_same_song_does_not_restart_it() -> void:
	AudioBus.play_music(BATTLE_SONG)
	var playback: AudioStreamPlayback = AudioBus._music_player.get_stream_playback()
	AudioBus.play_music(BATTLE_SONG)
	assert_same(AudioBus._music_player.get_stream_playback(), playback)
	AudioBus.stop_music(0.05)
	await wait_seconds(0.3)
	assert_false(AudioBus._music_player.playing)


func test_a_song_asked_during_the_fade_plays_at_full_volume() -> void:
	AudioBus.play_music(BATTLE_SONG)
	AudioBus.stop_music(0.1)
	AudioBus.play_music(BATTLE_SONG)
	await wait_seconds(0.3)
	assert_true(AudioBus._music_player.playing)
	assert_eq(AudioBus._music_player.volume_db, 0.0)
	AudioBus.stop_music(0.0)


func test_the_kings_song_grows_from_the_same_point() -> void:
	var songs: Array[AudioStream] = []
	for i: int in range(1, 4):
		songs.append(load("res://assets/musica/rei_%d.ogg" % i))
		assert_almost_eq(songs[i - 1].get_length(), songs[0].get_length(), 0.01)
	AudioBus.play_music(songs[0])
	await wait_seconds(0.6)
	var old: AudioStreamPlayer = AudioBus._music_player
	AudioBus.change_music(songs[1])
	await wait_seconds(0.2)
	assert_almost_eq(AudioBus._music_player.get_playback_position(), old.get_playback_position(), 0.08)
	await wait_seconds(AudioBus.CROSSFADE + 0.2)
	assert_false(is_instance_valid(old))
	assert_almost_eq(AudioBus._music_player.volume_db, 0.0, 0.01)
	AudioBus.change_music(songs[2])
	AudioBus.stop_music(0.1)
	await wait_seconds(AudioBus.CROSSFADE + 0.3)
	assert_false(AudioBus._music_player.playing, "parar no meio da passagem cala as duas")


func test_every_song_repeats() -> void:
	for file: String in ResourceLoader.list_directory("res://assets/musica"):
		assert_true((load("res://assets/musica/" + file) as AudioStreamOggVorbis).loop, file)


func test_the_map_song_continues_after_a_fight() -> void:
	var map_song: AudioStream = load("res://assets/musica/regiao_1.ogg")
	AudioBus._paused_at.clear()
	AudioBus.play_music(map_song, true)
	await wait_seconds(0.6)
	AudioBus.play_music(BATTLE_SONG)
	var place: float = AudioBus._paused_at[map_song]
	assert_gt(place, 0.2)
	AudioBus.play_music(map_song, true)
	await wait_seconds(0.2)
	assert_gt(AudioBus._music_player.get_playback_position(), place)
	AudioBus.stop_music(0.0)


func test_common_hits_have_three_versions() -> void:
	for hit: String in ["golpe", "golpe_forte", "golpe_no_heroi", "baque", "corte", "garras", "mordida"]:
		var versions: AudioStreamRandomizer = load(FOLDER + hit + ".tres")
		assert_eq(versions.streams_count, 3, hit)
		for i: int in versions.streams_count:
			assert_true(versions.get_stream(i) is AudioStreamWAV, "%s %d" % [hit, i])
		AudioBus._last_played.clear()
		AudioBus.play(versions)
	await wait_process_frames(3)
	assert_signal_emit_count(AudioBus, "played", 7)


func test_battle_sounds_are_sharp_and_stereo() -> void:
	for file: String in ResourceLoader.list_directory(FOLDER):
		var sound := load(FOLDER + file) as AudioStreamWAV
		if sound != null:
			assert_true(sound.stereo, file)
			assert_eq(sound.mix_rate, 44100, file)
			assert_eq(sound.loop_mode, AudioStreamWAV.LOOP_DISABLED, file)


## Um som só para muitas magias foi o que cansou da outra vez.
func test_no_sound_opens_a_third_of_the_spells() -> void:
	var uses: Dictionary[AudioStream, int] = {}
	var total: int = 0
	for file: String in ResourceLoader.list_directory("res://data/effects"):
		var effect: EffectData = load("res://data/effects/" + file)
		if effect.motion != EffectData.Motion.CAST or effect.steps.is_empty() or effect.steps[0].sound == null:
			continue
		total += 1
		uses[effect.steps[0].sound] = uses.get(effect.steps[0].sound, 0) + 1
	assert_gt(total, 50)
	for sound: AudioStream in uses:
		assert_lt(uses[sound] / float(total), 0.34, sound.resource_path)
