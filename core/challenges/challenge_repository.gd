class_name ChallengeRepository
extends RefCounted
## Lê e grava os desafios em um arquivo só, separado das campanhas.

var _path: String


func _init(path: String) -> void:
	_path = path


## Sem arquivo, ou com ele estragado, volta um registro vazio.
func read() -> ChallengeRecord:
	if not FileAccess.file_exists(_path):
		return ChallengeRecord.new()
	var parser := JSON.new()
	if parser.parse(FileAccess.get_file_as_string(_path)) != OK or not parser.data is Dictionary:
		return ChallengeRecord.new()
	return ChallengeRecord.from_dictionary(parser.data)


func write(record: ChallengeRecord) -> Error:
	return AtomicFile.write(_path, JSON.stringify(record.to_dictionary(), "\t"))
