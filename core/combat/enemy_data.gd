class_name EnemyData
extends Resource
## Ficha de um inimigo. Um .tres por inimigo em data/enemies/.

@export var id: StringName
@export var display_name: String
@export var is_boss: bool
## Contra ele, a peça que levanta o herói não funciona.
@export var denies_revival: bool = false
## Folha de 6 quadros: 2 de guarda, 3 de ataque, 1 de dano.
@export var battle_sheet: Texture2D
@export var voice: VoiceData
## Música da luta com ele. null: a comum, ou a de chefe.
@export var music: AudioStream
@export var life: float
@export var attack: float
@export var defense: float
## Golpes em ordem, um por turno; no fim, recomeça.
@export var moves: Array[EnemyMoveData] = []
## Golpe a mais, usado só por chefe nos modos que têm extra_boss_hits.
@export var extra_move: EnemyMoveData
## Etapas em ordem, para chefe. Com elas, os golpes vêm da etapa, não de moves.
@export var phases: Array[EnemyPhaseData] = []

@export_group("Conversa")
## Uma vez na campanha, entre dois turnos, quando a vida dele cai até talk_life. null: não conversa.
@export var talk: DialogueData
@export var talk_life: float = 0.5

@export_group("Couraça")
## Quando um golpe consome este estado, a couraça quebra. Vazio: não tem couraça.
@export var shell_breaker: StringName
@export var broken_defense: float
## Turnos com a couraça quebrada, contando o da quebra.
@export var broken_turns: int
@export var broken_label: String
@export var restored_label: String
@export var broken_sheet: Texture2D

@export_group("Escudo")
## Quanto do golpe do herói passa para os outros enquanto ele está de pé (0.5 = metade).
@export var cover_multiplier: float = 1.0

@export_group("Fogo no chão")
## Quanto da queimadura ele sente (0 = nada).
@export var fire_multiplier: float = 1.0
## Parte da vida máxima que o fogo devolve por turno.
@export var fire_heal_ratio: float

@export_group("Recompensa")
@export var level: int = 1
@export var experience: int
@export var coins: int


## Todos os golpes dele, sem repetir, na ordem em que a luta os mostra.
func all_moves() -> Array[EnemyMoveData]:
	var known: Array[EnemyMoveData] = []
	var lists: Array[EnemyMoveData] = moves.duplicate()
	for phase: EnemyPhaseData in phases:
		lists.append_array(phase.moves)
	if extra_move != null:
		lists.append(extra_move)
	for move: EnemyMoveData in lists:
		if not known.any(func(other: EnemyMoveData) -> bool: return other.id == move.id):
			known.append(move)
	return known


## Quem tem música por etapa já começa com a da primeira.
func song() -> AudioStream:
	return phases[0].music if not phases.is_empty() and phases[0].music != null else music
