class_name EnemyPhaseData
extends Resource
## Etapa da luta de um chefe: golpes próprios e uma ação que o herói não pode usar.

## O ataque básico nunca é proibido, para sempre haver o que fazer.
enum Ban { NONE, SKILLS, ITEM, DEFEND }

## Começa quando a vida do chefe cai até esta parte (1.0 = desde o início).
@export var life_ratio: float = 1.0
@export var moves: Array[EnemyMoveData] = []
@export var ban: Ban = Ban.NONE
## O que o chefe grita quando a etapa começa.
@export var announcement: String
## Aparência a partir desta etapa. null: continua a mesma.
@export var sheet: Texture2D
## Música a partir desta etapa, do mesmo tamanho da anterior: segue do mesmo ponto. null: continua a mesma.
@export var music: AudioStream
