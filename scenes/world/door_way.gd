class_name DoorWay
extends Resource
## Um dos jeitos de abrir uma porta trancada: de quem é e o que aparece na tela.

## Precisa ser igual a map_ability do herói.
@export var ability: StringName
## Verbo no aviso.
@export var action: String
@export var sheet: Texture2D
@export var frames: int = 1
@export var pixel_size: float = 1.0 / 24.0
## Por onde o desenho passa, a partir do pé da porta. Um ponto só: fica parado.
@export var path: Array[Vector3] = []
## O desenho aponta para onde vai, como uma flecha.
@export var points_ahead: bool
@export var repeats: int = 1
@export var seconds: float = 0.5
## Quanto o caminho muda a cada repetição.
@export var step: Vector3
## O desenho continua lá depois de abrir.
@export var stays: bool
## Tranco que a porta dá em cada repetição.
@export var jolt: Vector3
@export var sound: AudioStream
