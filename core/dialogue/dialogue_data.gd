class_name DialogueData
extends Resource
## Conversa em ordem. Um .tres por conversa em data/dialogues/.

@export var lines: Array[DialogueLine] = []


## Só as falas que existem para este herói.
func lines_for(hero_id: StringName) -> Array[DialogueLine]:
	return lines.filter(func(line: DialogueLine) -> bool: return line.text_for(hero_id) != "")
