class_name BattleRequest
extends RefCounted
## Quem enfrentar e para onde voltar no mapa depois da luta.

## Cenário de luta comum, à beira do lago.
const DEFAULT_STAGE: String = "res://scenes/battle/battle.tscn"

var enemies: Array[EnemyData]
var room_path: String
var encounter_id: StringName
var encounter_position: Vector3
## A luta começou na saída da sala: o herói volta para antes dela, mesmo vencendo.
var is_at_exit: bool = false
var hero_position: Vector3
## Cena de batalha: a sala escolhe o cenário.
var stage: String = DEFAULT_STAGE
var is_retry: bool = false
## Desafio: ele entra inteiro, e depois da luta tudo volta ao que era.
var is_challenge: bool = false
## A Fila dos Vencidos em andamento. Com ela, quem luta é a cópia do herói que ela guarda.
var run: QueueRun
## Preenchido quando a luta acaba.
var report: BattleReport


func _init(enemy_list: Array[EnemyData], room: String, hero_place: Vector3) -> void:
	enemies = enemy_list
	room_path = room
	hero_position = hero_place
	encounter_position = hero_place
