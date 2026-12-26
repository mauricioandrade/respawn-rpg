class_name DialogueLine
extends Resource
## Uma fala. Sem speaker, quem fala é o herói da campanha.

@export var speaker: SpeakerData
@export_multiline var text: String
## Versão própria de algum herói, no lugar de text. Chave: id do herói.
@export var hero_texts: Dictionary[StringName, String] = {}


func text_for(hero_id: StringName) -> String:
	return hero_texts.get(hero_id, text)
