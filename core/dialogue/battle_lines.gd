class_name BattleLines
extends Resource
## Frases curtas de um herói no meio da luta. Um .tres por herói em data/battle_lines/.

enum Moment { START, LOW_LIFE, SPELL_BROKEN, VICTORY }

@export var texts: Dictionary[Moment, String] = {}
