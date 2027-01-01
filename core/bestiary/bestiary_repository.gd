class_name BestiaryRepository
extends RefCounted
## Lê e grava o livro de criaturas em um arquivo só, separado das campanhas.

var _path: String


func _init(path: String) -> void:
	_path = path


## Sem arquivo, ou com ele estragado, volta um livro vazio.
func read() -> BestiaryRecord:
	if not FileAccess.file_exists(_path):
		return BestiaryRecord.new()
	var parser := JSON.new()
	if parser.parse(FileAccess.get_file_as_string(_path)) != OK or not parser.data is Dictionary:
		return BestiaryRecord.new()
	return BestiaryRecord.from_dictionary(parser.data)


func write(record: BestiaryRecord) -> Error:
	return AtomicFile.write(_path, JSON.stringify(record.to_dictionary(), "\t"))
