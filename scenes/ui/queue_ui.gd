class_name QueueUI
extends PixelCanvas
## A Fila dos Vencidos entre uma luta e outra: quem já caiu, quem vem agora e como o herói está.

const START_TEXT: String = "Seis nomes vencidos, um atrás do outro. Quem cair volta ao primeiro."
const NEXT_TEXT: String = "Vida, magia e itens seguem como estão para a próxima luta."
const CAMP_TEXT: String = "Três nomes riscados. Alguém deixou uma fogueira acesa entre um e outro."
const END_TEXT: String = "Os seis nomes estão riscados. A fila acabou."
const LOST_TEXT: String = "A fila parou aqui: %s. A próxima começa do primeiro nome."
const REST_SOUND: AudioStream = preload("res://assets/sons/mundo/descanso.wav")

var _run: QueueRun

@onready var _portrait: CreaturePortrait = $Panel/Portrait
@onready var _names: Label = $Panel/Names
@onready var _status: Label = $Panel/Status
@onready var _message: Label = $Panel/Message
@onready var _list: RowList = $Panel/List


func _ready() -> void:
	super()
	hide()
	_list.cancelled.connect(_on_cancelled)


## Use com await: devolve true se ele quer lutar. best: o melhor total dele, ou zero.
func ask(run: QueueRun, best: int) -> bool:
	_run = run
	var names: Array[String] = []
	for i: int in run.size():
		names.append("%s %s" % ["[x]" if i < run.wins else "[ ]", run.foe_at(i).display_name])
	_names.text = "\n".join(names)
	_portrait.show_creature(run.foe_at(mini(run.wins, run.size() - 1)).battle_sheet, true)
	_status.text = _status_text()
	_message.text = _message_text(best)
	if run.is_at_camp() and not run.is_lost:
		AudioBus.play(REST_SOUND, 0.0, false)
	var texts: Array[String] = _options()
	var enabled: Array[bool] = []
	enabled.resize(texts.size())
	enabled.fill(true)
	show()
	_list.show_rows(texts, enabled)
	var index: int = await _list.chosen
	hide()
	return index < texts.size() - 1


func _options() -> Array[String]:
	if _run.is_finished():
		return ["Fechar"]
	if _run.is_lost:
		return ["Tentar de novo", "Fechar"]
	if _run.wins == 0:
		return ["Começar", "Voltar"]
	return ["Seguir", "Desistir"]


func _status_text() -> String:
	var text: String = "Turnos: %d" % _run.turns
	if _run.is_lost:
		return text
	var hero: HeroProgress = _run.progress
	text += "\nVida %d de %d\nMagia %d de %d" % [roundi(hero.life), roundi(hero.stats.life), hero.magic, hero.stats.magic]
	for item: ItemData in hero.items:
		if hero.items[item] > 0:
			text += "\n%s: %d" % [item.display_name, hero.items[item]]
	return text


func _message_text(best: int) -> String:
	if _run.is_lost:
		return LOST_TEXT % _run.foe_at(_run.wins).display_name
	if _run.is_finished():
		return "%s\nTotal: %d turnos. O melhor: %d." % [END_TEXT, _run.turns, best]
	if _run.is_at_camp():
		return CAMP_TEXT
	if _run.wins == 0:
		return START_TEXT
	return NEXT_TEXT


# No meio da fila, o Esc só aponta a desistência: sair sem querer perderia tudo.
func _on_cancelled() -> void:
	var last: int = _options().size() - 1
	if _run.wins > 0 and not _run.is_lost and not _run.is_finished():
		_list.point_to(last)
	else:
		_list.chosen.emit(last)
