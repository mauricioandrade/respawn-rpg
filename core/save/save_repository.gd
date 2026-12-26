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


## Grava em um temporário e só então troca, para uma queda no meio não estragar o save.
func write(data: SaveData) -> Error:
	var error: Error = DirAccess.make_dir_recursive_absolute(_directory)
	if error != OK:
		return error
	var path: String = path_for(data.hero_id)
	var temporary: String = path + ".tmp"
	var file: FileAccess = FileAccess.open(temporary, FileAccess.WRITE)
	if file == null:
		return FileAccess.get_open_error()
	file.store_string(JSON.stringify(data.to_dictionary(), "\t"))
	file.flush()
	error = file.get_error()
	file.close()
	if error != OK:
		return error
	return DirAccess.rename_absolute(temporary, path)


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
