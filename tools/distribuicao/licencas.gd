extends SceneTree
## Escreve as licenças do motor e do que vem dentro dele: godot --headless -s <este arquivo> -- <destino>


func _initialize() -> void:
	var file: FileAccess = FileAccess.open(OS.get_cmdline_user_args()[0], FileAccess.WRITE)
	file.store_line("Este jogo usa Godot Engine, disponível sob a licença abaixo.\n")
	file.store_line(Engine.get_license_text())
	file.store_line("\nComponentes de terceiros dentro do motor\n")
	for component: Dictionary in Engine.get_copyright_info():
		file.store_line(component.name)
		for part: Dictionary in component.parts:
			file.store_line("  Copyright: %s\n  Licença: %s" % ["; ".join(part.copyright), part.license])
	var licenses: Dictionary = Engine.get_license_info()
	for title: String in licenses:
		file.store_line("\n==== %s ====\n%s" % [title, licenses[title]])
	quit()
