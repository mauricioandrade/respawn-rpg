class_name VoiceData
extends Resource
## Voz de uma família de inimigos ou de um chefe. Um .tres por voz em data/voices/.

## Quando a luta começa.
@export var entrance: AudioStream
## Quando muda de etapa. null: toca o aviso comum.
@export var rage: AudioStream
## Quando cai.
@export var defeat: AudioStream
