class_name AchievementData
extends Resource
## Uma conquista. Cada tipo de condição é uma classe filha; conquista nova é só um .tres novo na lista.

@export var id: StringName
@export var display_name: String
@export_multiline var description: String
@export var icon: Texture2D
## Até ser ganha, a tela não conta qual é.
@export var is_secret: bool = false


func is_met(_facts: AchievementFacts) -> bool:
	return false


## Quanto já foi feito e quanto precisa, para as que se fazem aos poucos. Zero: não há o que contar.
func progress(_facts: AchievementFacts) -> Vector2i:
	return Vector2i.ZERO
