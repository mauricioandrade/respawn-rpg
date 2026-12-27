class_name ChoiceUI
extends PixelCanvas
## Pergunta com respostas em lista. Não dá para sair sem escolher.

@onready var _question: Label = $Panel/Question
@onready var _list: RowList = $Panel/List


## Use com await: volta com a opção escolhida.
func ask(choice: ChoiceData) -> ChoiceOption:
	var texts: Array[String] = []
	var enabled: Array[bool] = []
	for option: ChoiceOption in choice.options:
		texts.append(option.text)
		enabled.append(true)
	_question.text = choice.question
	_list.show_rows(texts, enabled)
	show()
	var index: int = await _list.chosen
	hide()
	return choice.options[index]
