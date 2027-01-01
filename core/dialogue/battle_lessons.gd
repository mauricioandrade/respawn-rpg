class_name BattleLessons
extends Resource
## O que se ensina nas primeiras lutas da campanha, uma lição por turno, na ordem.

@export var lessons: Array[BattleLesson] = []
## Daí em diante ninguém precisa mais delas. Vale também para save antigo.
@export var last_level: int = 3


## null: não há mais o que ensinar.
func next_for(progress: HeroProgress, has_press: bool = true) -> BattleLesson:
	if progress.level > last_level:
		return null
	for lesson: BattleLesson in lessons:
		if not progress.is_cleared(lesson.id) and (has_press or not lesson.is_about_press):
			return lesson
	return null
