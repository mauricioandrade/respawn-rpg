class_name SpeakerData
extends Resource
## Quem fala em um diálogo, fora o herói. Um .tres por personagem em data/speakers/.

@export var display_name: String
@export var portrait: Texture2D
## Som e tom das letras enquanto ele fala.
@export var letter_sound: AudioStream = preload("res://assets/sons/mundo/letra.wav")
@export var letter_pitch: float = 1.0
