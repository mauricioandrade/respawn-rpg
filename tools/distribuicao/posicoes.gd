extends SceneTree
## Escreve lugar e tamanho de cada peça de interface das cenas no arquivo pedido.
## exportar.sh roda no projeto e no pacote e compara: a exportação já deslocou a caixa de fala uma vez.

var _lines: PackedStringArray = []


func _initialize() -> void:
	await process_frame
	_read_folder("res://scenes/")
	var file: FileAccess = FileAccess.open(OS.get_cmdline_user_args()[0], FileAccess.WRITE)
	file.store_string("\n".join(_lines) + "\n")
	file.close()
	quit()


func _read_folder(folder: String) -> void:
	for file: String in ResourceLoader.list_directory(folder):
		if file.ends_with("/"):
			_read_folder(folder + file)
		elif file.ends_with(".tscn"):
			var scene: Node = (load(folder + file) as PackedScene).instantiate()
			for node: Node in scene.find_children("*", "Control", true, false):
				var control := node as Control
				_lines.append("%s %s %s %s" % [folder + file, scene.get_path_to(node), control.position, control.size])
			scene.free()
