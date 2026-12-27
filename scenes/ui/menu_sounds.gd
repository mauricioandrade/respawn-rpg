class_name MenuSounds
extends RefCounted
## Sons de escolher numa lista, iguais em todas as telas.

const MOVE: AudioStream = preload("res://assets/sons/batalha/cursor.wav")
const CONFIRM: AudioStream = preload("res://assets/sons/batalha/confirma.wav")
const BACK: AudioStream = preload("res://assets/sons/batalha/volta.wav")
const DENIED: AudioStream = preload("res://assets/sons/batalha/negado.wav")


static func move() -> void:
	AudioBus.play(MOVE, 0.0, false)


static func confirm() -> void:
	AudioBus.play(CONFIRM, 0.0, false)


static func back() -> void:
	AudioBus.play(BACK, 0.0, false)


static func denied() -> void:
	AudioBus.play(DENIED, 0.0, false)
