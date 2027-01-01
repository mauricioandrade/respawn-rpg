extends GutTest
## Dois nós irmãos com o mesmo nome: o Godot solta um deles ao abrir a cena, e ele some da sala.


func test_siblings_never_share_a_name() -> void:
	var pattern := RegEx.create_from_string("\\[node name=\"([^\"]+)\"[^\\]]*?parent=\"([^\"]*)\"")
	var scenes: Array[String] = []
	for folder: String in ["res://scenes/world/", "res://scenes/battle/", "res://scenes/prologue/"]:
		for file: String in DirAccess.get_files_at(folder):
			if file.ends_with(".tscn"):
				scenes.append(folder + file)
	assert_gt(scenes.size(), 50)
	for scene: String in scenes:
		var seen: Dictionary[String, bool] = {}
		for found: RegExMatch in pattern.search_all(FileAccess.get_file_as_string(scene)):
			var path: String = "%s/%s" % [found.get_string(2), found.get_string(1)]
			assert_false(seen.has(path), "%s repete %s" % [scene, path])
			seen[path] = true
