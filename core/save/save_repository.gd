class_name SaveRepository
extends RefCounted
## Lê e grava um arquivo JSON por herói.

var _directory: String


func _init(directory: String) -> void:
	_directory = directory


func path_for(hero_id: StringName) -> String:
	return _directory.path_join("%s.json" % hero_id)


## Quando foi gravado, para achar a campanha mais recente. 0: não existe.
func saved_at(hero_id: StringName) -> int:
	return FileAccess.get_modified_time(path_for(hero_id)) if FileAccess.file_exists(path_for(hero_id)) else 0


func write(data: SaveData) -> Error:
	return AtomicFile.write(path_for(data.hero_id), JSON.stringify(data.to_dictionary(), "\t"))


func read(hero_id: StringName) -> SaveResult:
	var path: String = path_for(hero_id)
	if not FileAccess.file_exists(path):
		return SaveResult.new(SaveResult.Status.MISSING)
	var parser := JSON.new()
	if parser.parse(FileAccess.get_file_as_string(path)) != OK or not parser.data is Dictionary:
		return SaveResult.new(SaveResult.Status.CORRUPT)
	var content: Dictionary = parser.data
	var version: Variant = content.get("version")
	if not version is float or version < 1.0:
		return SaveResult.new(SaveResult.Status.CORRUPT)
	if version > SaveData.VERSION:
		return SaveResult.new(SaveResult.Status.NEWER_VERSION)
	var data: SaveData = SaveData.from_dictionary(content)
	if data == null or data.hero_id != hero_id:
		return SaveResult.new(SaveResult.Status.CORRUPT)
	return SaveResult.new(SaveResult.Status.OK, data)
