class_name ChoiceData
extends Resource
## Pergunta com respostas para o jogador escolher. Um .tres por pergunta em data/choices/.

@export_multiline var question: String
@export var options: Array[ChoiceOption] = []
