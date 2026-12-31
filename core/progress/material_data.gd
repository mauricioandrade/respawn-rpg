class_name MaterialData
extends Resource
## O que os inimigos deixam para a forja. Um .tres por material em data/forge/materials/.

## Relíquias são diferentes no nome, mas valem igual.
enum Kind { COMMON, SOUL, RELIC }

@export var id: StringName
@export var display_name: String
## Cabe na coluna da forja.
@export var short_name: String
@export var icon: Texture2D
@export var kind: Kind
## Lutas que deixam uma unidade. Cada uma é vencida uma vez só na campanha.
@export var sources: Array[StringName] = []
