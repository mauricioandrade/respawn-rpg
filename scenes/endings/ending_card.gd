class_name EndingCard
extends PixelCanvas
## O cartão de fim: qual final foi, com quem, e quantos heróis já chegaram até aqui.

signal _closed

const FADE_SECONDS: float = 0.8

var _is_waiting: bool = false

@onready var _screen: Control = $Screen
@onready var _title: Label = $Screen/Title
@onready var _summary: Label = $Screen/Summary
@onready var _count: Label = $Screen/Count


## Use com await: volta quando o jogador confirmar.
func present(ending: EndingData, finished: int, total: int) -> void:
	_title.text = "Final: %s" % ending.title
	_summary.text = ending.summary
	_count.text = _count_text(finished, total)
	_screen.modulate.a = 0.0
	show()
	var tween: Tween = create_tween()
	tween.tween_property(_screen, "modulate:a", 1.0, FADE_SECONDS)
	await tween.finished
	_is_waiting = true
	await _closed


func _count_text(finished: int, total: int) -> String:
	if finished >= total:
		return "Os %d heróis chegaram ao fim." % total
	return "Heróis que chegaram ao fim: %d de %d" % [finished, total]


func _unhandled_input(event: InputEvent) -> void:
	if not _is_waiting or event.is_echo():
		return
	var click := event as InputEventMouseButton
	if event.is_action_pressed("interact") or event.is_action_pressed("ui_accept") or (click != null and click.pressed):
		get_viewport().set_input_as_handled()
		_is_waiting = false
		_closed.emit()
