class_name EndingRepository
extends RefCounted
## Lê e grava os finais já vistos, em um arquivo só, separado das campanhas.

var _path: String


func _init(path: String) -> void:
	_path = path


## Sem arquivo, ou com ele estragado, volta um registro vazio.
func read() -> EndingRecord:
	if not FileAccess.file_exists(_path):
		return EndingRecord.new()
	var parser := JSON.new()
	if parser.parse(FileAccess.get_file_as_string(_path)) != OK or not parser.data is Dictionary:
		return EndingRecord.new()
	return EndingRecord.from_dictionary(parser.data)


func write(record: EndingRecord) -> Error:
	return AtomicFile.write(_path, JSON.stringify(record.to_dictionary(), "\t"))
