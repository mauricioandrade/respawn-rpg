class_name FrameSet
extends RefCounted
## Quais quadros da folha servem para cada momento da luta.
## Há três folhas: a do herói (9 quadros), a curta (6) e a longa (12) dos inimigos.

## Quadro de inimigo é quase quadrado: com 12, a folha passa desta proporção.
const LONG_SHEET_RATIO: float = 12.0

var count: int
var idle: Array[int]
var idle_seconds: float
## Preparo, até o golpe sair. O último fica parado esperando.
var windup: Array[int]
var strike: int
var recover: Array[int]
## Magia: o quadro em que ela sai e, só nos heróis, os que se repetem enquanto ele canaliza.
var release: int
var channel: Array[int] = []
var hurt: int
## Vazio: quem cai é girado inteiro.
var defeat: Array[int] = []


static func of_hero() -> FrameSet:
	var frames := _short()
	frames.count = 9
	frames.channel = [6, 7]
	frames.release = 8
	return frames


static func of_enemy(sheet: Texture2D) -> FrameSet:
	if float(sheet.get_width()) / sheet.get_height() < LONG_SHEET_RATIO:
		return _short()
	var frames := FrameSet.new()
	frames.count = 12
	frames.idle = [0, 1, 2, 3]
	frames.idle_seconds = 0.24
	frames.windup = [4, 5]
	frames.strike = 6
	frames.release = 6
	frames.recover = [7, 8]
	frames.hurt = 9
	frames.defeat = [10, 11]
	return frames


static func _short() -> FrameSet:
	var frames := FrameSet.new()
	frames.count = 6
	frames.idle = [0, 1]
	frames.idle_seconds = 0.5
	frames.windup = [2]
	frames.strike = 3
	frames.release = 3
	frames.recover = [4]
	frames.hurt = 5
	return frames


func idle_frame(time: float) -> int:
	return idle[int(absf(time) / idle_seconds) % idle.size()]
