class_name HintLabel
extends Label
## Dica de botão que muda de nome quando o jogador troca de teclado para controle.

## O texto com as marcas de Controls. Sem nada, vale o que está escrito na cena.
var raw: String:
	set(value):
		raw = value
		text = Controls.text(raw)


func _ready() -> void:
	if raw.is_empty():
		raw = text
	Controls.device_changed.connect(func() -> void: text = Controls.text(raw))
