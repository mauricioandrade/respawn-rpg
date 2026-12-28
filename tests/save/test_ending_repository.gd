extends GutTest
## Os finais vistos ficam guardados à parte, e um arquivo estragado não derruba nada.

const FILE: String = "user://test_finais/finais.json"
const HEROES: Array[StringName] = [&"binga", &"dodo"]

var _endings := EndingRepository.new(FILE)


func after_each() -> void:
	if not DirAccess.dir_exists_absolute(FILE.get_base_dir()):
		return
	for file: String in DirAccess.get_files_at(FILE.get_base_dir()):
		DirAccess.remove_absolute(FILE.get_base_dir().path_join(file))
	DirAccess.remove_absolute(FILE.get_base_dir())


func _write(content: String) -> void:
	DirAccess.make_dir_recursive_absolute(FILE.get_base_dir())
	var file := FileAccess.open(FILE, FileAccess.WRITE)
	file.store_string(content)
	file.close()


func test_starts_empty() -> void:
	var record: EndingRecord = _endings.read()
	assert_false(record.has_finished(&"binga"))
	assert_eq(record.finished_among(HEROES), 0)
	assert_false(record.saw_true_ending)


func test_remembers_who_finished() -> void:
	var record: EndingRecord = _endings.read()
	record.add(&"binga", &"voltar")
	record.add(&"binga", &"voltar")
	record.add(&"binga", &"ficar")
	assert_eq(_endings.write(record), OK)
	var again: EndingRecord = _endings.read()
	assert_true(again.has_finished(&"binga"))
	assert_eq(again.finished_among(HEROES), 1, "dois finais do mesmo herói contam uma vez")
	assert_false(again.has_all(HEROES))
	again.add(&"dodo", &"ficar")
	again.saw_true_ending = true
	_endings.write(again)
	assert_true(_endings.read().has_all(HEROES))
	assert_true(_endings.read().saw_true_ending)
	assert_false(FileAccess.file_exists(FILE + ".tmp"))


func test_broken_file_reads_as_empty(content: String = use_parameters([
	"", "{", "[]", '{"heroes": 3}', '{"heroes": {"binga": "voltar"}}', '{"heroes": {"binga": [1]}}', '{"true_ending": "sim"}',
])) -> void:
	_write(content)
	var record: EndingRecord = _endings.read()
	assert_false(record.has_finished(&"binga"))
	assert_false(record.saw_true_ending)
