class_name FrameSet
extends RefCounted
## Quais quadros da folha servem para cada momento da luta.
## São quatro: a curta (9) e a longa (26) dos heróis, a curta (6) e a longa (12) dos inimigos.

## Quadro de inimigo é quase quadrado: com 12, a folha passa desta proporção.
const LONG_SHEET_RATIO: float = 12.0
## A curta do herói tem proporção 12, e a longa passa de 34.
const LONG_HERO_RATIO: float = 20.0

var count: int
var idle: Array[int]
var idle_seconds: float
## Preparo, até o golpe sair. O último fica parado esperando.
var windup: Array[int]
var strike: int
## Logo depois de acertar, antes da volta. Vazio: o quadro do golpe espera.
var follow: Array[int] = []
var recover: Array[int]
## Magia: o quadro em que ela sai e, só nos heróis, os que se repetem enquanto ele canaliza.
var release: int
var channel: Array[int] = []
## Depois que a magia sai. Vazio: o quadro dela espera.
var settle: Array[int] = []
var hurt: int
## Vazio: quem cai é girado inteiro.
var defeat: Array[int] = []
## O primeiro é a passagem; os outros se repetem. Vazio: continua em guarda.
var victory: Array[int] = []


static func of_hero(sheet: Texture2D) -> FrameSet:
	if float(sheet.get_width()) / sheet.get_height() > LONG_HERO_RATIO:
		return _long_hero()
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


static func _long_hero() -> FrameSet:
	var frames := FrameSet.new()
	frames.count = 26
	# Pisca uma vez a cada três respirações.
	frames.idle = [0, 1, 2, 3, 0, 1, 2, 3, 0, 4, 2, 3]
	frames.idle_seconds = 0.24
	frames.windup = [5, 6, 7]
	frames.strike = 8
	frames.follow = [8, 9]
	frames.recover = [10, 11]
	frames.hurt = 12
	frames.channel = [13, 14, 15, 16]
	frames.release = 17
	frames.settle = [17, 18]
	frames.defeat = [19, 20, 21, 22]
	frames.victory = [23, 24, 25]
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
