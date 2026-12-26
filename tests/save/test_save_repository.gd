extends GutTest

const DIRECTORY: String = "user://test_saves"

var _repository: SaveRepository


func before_each() -> void:
	_repository = SaveRepository.new(DIRECTORY)
	_clear()


func after_all() -> void:
	_clear()
	DirAccess.remove_absolute(DIRECTORY)


func _clear() -> void:
	if DirAccess.dir_exists_absolute(DIRECTORY):
		for file: String in DirAccess.get_files_at(DIRECTORY):
			DirAccess.remove_absolute(DIRECTORY.path_join(file))


func _write_raw(text: String) -> void:
	DirAccess.make_dir_recursive_absolute(DIRECTORY)
	var file := FileAccess.open(_repository.path_for(&"binga"), FileAccess.WRITE)
	file.store_string(text)
	file.close()


func test_round_trip() -> void:
	assert_eq(_repository.write(SaveData.new(&"binga", &"aventura", &"room_1d", &"FromLeft")), OK)
	var result := _repository.read(&"binga")
	assert_eq(result.status, SaveResult.Status.OK)
	assert_eq(result.data.hero_id, &"binga")
	assert_eq(result.data.mode_id, &"aventura")
	assert_eq(result.data.room_id, &"room_1d")
	assert_eq(result.data.spawn, &"FromLeft")


func test_missing_save() -> void:
	assert_eq(_repository.read(&"binga").status, SaveResult.Status.MISSING)


func test_each_hero_has_its_own_save() -> void:
	_repository.write(SaveData.new(&"binga", &"aventura", &"room_1a", &"Start"))
	_repository.write(SaveData.new(&"dodo", &"historia", &"room_1d", &"FromLeft"))
	_repository.write(SaveData.new(&"binga", &"aventura", &"room_1d", &"FromLeft"))
	assert_eq(_repository.read(&"binga").data.room_id, &"room_1d")
	assert_eq(_repository.read(&"dodo").data.mode_id, &"historia")
	assert_eq(_repository.read(&"daniel").status, SaveResult.Status.MISSING)


func test_writing_leaves_no_temporary_file() -> void:
	_repository.write(SaveData.new(&"binga", &"aventura", &"room_1a", &"Start"))
	assert_eq(DirAccess.get_files_at(DIRECTORY), PackedStringArray(["binga.json"]))


func test_damaged_files_are_corrupt(text: String = use_parameters([
	"",
	"{ isto não é json",
	"[]",
	"{}",
	'{"version": "1", "hero": "binga", "mode": "aventura", "room": "room_1a", "spawn": "Start"}',
	'{"version": 0, "hero": "binga", "mode": "aventura", "room": "room_1a", "spawn": "Start"}',
	'{"version": 1, "hero": "binga", "mode": "aventura", "room": "room_1a"}',
	'{"version": 1, "hero": "binga", "mode": 3, "room": "room_1a", "spawn": "Start"}',
	'{"version": 1, "hero": "dodo", "mode": "aventura", "room": "room_1a", "spawn": "Start"}',
	'{"version": 1, "hero": "binga", "mode": "aventura", "room": "../ui/hero_select", "spawn": "Start"}',
])) -> void:
	_write_raw(text)
	var result := _repository.read(&"binga")
	assert_eq(result.status, SaveResult.Status.CORRUPT)
	assert_null(result.data)


func test_newer_version_is_not_read() -> void:
	_write_raw('{"version": 99, "hero": "binga"}')
	assert_eq(_repository.read(&"binga").status, SaveResult.Status.NEWER_VERSION)


func test_progress_round_trip() -> void:
	var progress := ProgressSnapshot.new()
	progress.level = 3
	progress.experience = 12
	progress.life = 41.5
	progress.magic = 9
	progress.coins = 27
	progress.items = {&"pocao": 2}
	progress.skills = [&"poca"]
	progress.cleared = [&"1d_lobo"]
	_repository.write(SaveData.new(&"binga", &"aventura", &"room_1d", &"FromLeft", progress))
	var result := _repository.read(&"binga")
	assert_eq(result.status, SaveResult.Status.OK)
	assert_eq_deep(result.data.progress.to_dictionary(), progress.to_dictionary())


func test_version_one_still_opens_without_progress() -> void:
	_write_raw('{"version": 1, "hero": "binga", "mode": "aventura", "room": "room_1d", "spawn": "FromLeft"}')
	var result := _repository.read(&"binga")
	assert_eq(result.status, SaveResult.Status.OK)
	assert_eq(result.data.room_id, &"room_1d")
	assert_null(result.data.progress)


func test_damaged_progress_is_corrupt(change: Array = use_parameters([
	["level", 0], ["level", "3"], ["coins", -1], ["life", null], ["items", []], ["items", {"pocao": "x"}],
	["skills", [1]], ["cleared", {}],
])) -> void:
	var progress: Dictionary = ProgressSnapshot.new().to_dictionary()
	progress[change[0]] = change[1]
	_write_raw(JSON.stringify({
		"version": 2, "hero": "binga", "mode": "aventura", "room": "room_1a", "spawn": "Start", "progress": progress,
	}))
	assert_eq(_repository.read(&"binga").status, SaveResult.Status.CORRUPT)


func test_version_two_needs_progress() -> void:
	_write_raw('{"version": 2, "hero": "binga", "mode": "aventura", "room": "room_1a", "spawn": "Start"}')
	assert_eq(_repository.read(&"binga").status, SaveResult.Status.CORRUPT)
