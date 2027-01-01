extends GutTest
## Preferências gravadas: voltam iguais, e arquivo ruim vira o padrão.

const PATH: String = "user://test_opcoes.json"


func after_each() -> void:
	if FileAccess.file_exists(PATH):
		DirAccess.remove_absolute(PATH)


func _write(text: String) -> void:
	var file: FileAccess = FileAccess.open(PATH, FileAccess.WRITE)
	file.store_string(text)
	file.close()


func test_what_is_written_comes_back() -> void:
	var data := SettingsData.new()
	data.is_fullscreen = true
	data.music = 3
	data.effects = 0
	data.ambience = 7
	data.moves_camera = false
	data.has_fast_battles = true
	data.has_timed_press = false
	assert_eq(data.write(PATH), OK)
	assert_eq(SettingsData.read(PATH).to_dictionary(), data.to_dictionary())


func test_a_missing_or_broken_file_gives_the_defaults() -> void:
	var defaults: Dictionary = SettingsData.new().to_dictionary()
	assert_eq(SettingsData.read(PATH).to_dictionary(), defaults)
	for text: String in ["{", "[]", '{"music": "alto", "fullscreen": 1}']:
		_write(text)
		assert_eq(SettingsData.read(PATH).to_dictionary(), defaults, text)


func test_volume_stays_in_range() -> void:
	_write('{"music": 99, "effects": -4}')
	var data := SettingsData.read(PATH)
	assert_eq(data.music, SettingsData.MAX_VOLUME)
	assert_eq(data.effects, 0)
