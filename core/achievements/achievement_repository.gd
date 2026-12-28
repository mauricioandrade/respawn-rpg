class_name AchievementRepository
extends RefCounted
## Lê e grava as conquistas em um arquivo só, separado das campanhas.

var _path: String


func _init(path: String) -> void:
	_path = path


## Sem arquivo, ou com ele estragado, volta um registro vazio.
func read() -> AchievementRecord:
	if not FileAccess.file_exists(_path):
		return AchievementRecord.new()
	var parser := JSON.new()
	if parser.parse(FileAccess.get_file_as_string(_path)) != OK or not parser.data is Dictionary:
		return AchievementRecord.new()
	return AchievementRecord.from_dictionary(parser.data)


func write(record: AchievementRecord) -> Error:
	return AtomicFile.write(_path, JSON.stringify(record.to_dictionary(), "\t"))
