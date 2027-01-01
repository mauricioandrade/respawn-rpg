extends Node
## Aplica e grava as preferências. F11 ou Alt+Enter trocam a tela cheia em qualquer lugar.

signal changed

const PATH: String = "user://opcoes.json"

## Trocável nos testes, para não mexer nas preferências de verdade.
var path: String = PATH
var data: SettingsData

var _base_volumes: Dictionary[StringName, float] = {}
var _window_mode: Window.Mode = Window.MODE_WINDOWED


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	for bus: StringName in [AudioBus.MUSIC_BUS, AudioBus.BUS, AudioBus.AMBIENCE_BUS]:
		_base_volumes[bus] = AudioServer.get_bus_volume_db(AudioServer.get_bus_index(bus))
	load_from(path)


func load_from(file: String) -> void:
	path = file
	data = SettingsData.read(path)
	_apply()


func change_music(volume: int) -> void:
	data.music = volume
	_save()


func change_effects(volume: int) -> void:
	data.effects = volume
	_save()


func change_ambience(volume: int) -> void:
	data.ambience = volume
	_save()


func toggle_camera() -> void:
	data.moves_camera = not data.moves_camera
	_save()


func toggle_battle_speed() -> void:
	data.has_fast_battles = not data.has_fast_battles
	_save()


func toggle_timed_press() -> void:
	data.has_timed_press = not data.has_timed_press
	_save()


func toggle_fullscreen() -> void:
	data.is_fullscreen = not data.is_fullscreen
	_save()


func _input(event: InputEvent) -> void:
	var key := event as InputEventKey
	if key == null or not key.pressed or key.echo:
		return
	if key.keycode == KEY_F11 or key.keycode == KEY_ENTER and key.alt_pressed:
		toggle_fullscreen()
		get_viewport().set_input_as_handled()


func _save() -> void:
	_apply()
	var error: Error = data.write(path)
	if error != OK:
		push_warning("Não consegui gravar as opções: %s" % error_string(error))


func _apply() -> void:
	_set_volume(AudioBus.MUSIC_BUS, data.music)
	_set_volume(AudioBus.BUS, data.effects)
	_set_volume(AudioBus.AMBIENCE_BUS, data.ambience)
	var window: Window = get_window()
	var is_full: bool = window.mode == Window.MODE_FULLSCREEN
	if data.is_fullscreen and not is_full:
		# Quem jogava maximizado volta para maximizado.
		_window_mode = window.mode
		window.mode = Window.MODE_FULLSCREEN
	elif not data.is_fullscreen and is_full:
		window.mode = _window_mode
	changed.emit()


func _set_volume(bus: StringName, volume: int) -> void:
	var index: int = AudioServer.get_bus_index(bus)
	AudioServer.set_bus_mute(index, volume == 0)
	if volume > 0:
		AudioServer.set_bus_volume_db(index, _base_volumes[bus] + linear_to_db(float(volume) / SettingsData.MAX_VOLUME))
