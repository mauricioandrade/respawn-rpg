class_name DialogueUI
extends PixelCanvas
## Toca uma conversa inteira, uma fala por vez.

signal _finished

var is_playing: bool = false
## No prólogo o retrato do herói também é o da Terra.
var in_earth_clothes: bool = false

var _lines: Array[DialogueLine] = []

@onready var _box: DialogueBox = $Box


## Use com await: volta quando a última fala for confirmada.
func play(dialogue: DialogueData) -> void:
	_lines = dialogue.lines_for(GameState.hero_or_default().id)
	if _lines.is_empty():
		return
	is_playing = true
	_show_next()
	await _finished


func _unhandled_input(event: InputEvent) -> void:
	if not is_playing or event.is_echo():
		return
	if event.is_action_pressed("interact") or event.is_action_pressed("ui_accept"):
		get_viewport().set_input_as_handled()
		if _box.advance():
			_show_next()


func _show_next() -> void:
	if _lines.is_empty():
		is_playing = false
		_box.hide()
		_finished.emit()
		return
	var line: DialogueLine = _lines.pop_front()
	var hero: HeroData = GameState.hero_or_default()
	if line.speaker != null:
		_box.show_line(line.speaker.display_name, line.speaker.portrait, line.text_for(hero.id))
	else:
		_box.show_line(hero.display_name, hero.portrait_for(in_earth_clothes), line.text_for(hero.id))
