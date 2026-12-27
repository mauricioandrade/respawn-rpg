class_name EffectStep
extends Resource
## Uma peça de um efeito de batalha: desenho, som, luz, fagulhas ou tremor.
## As peças são independentes, para uma habilidade nova poder juntar as de outras.

enum Place {
	SOURCE, ## em quem age
	TARGET, ## em cada alvo
	TRAVEL, ## voa de quem age até cada alvo
}

@export var place: Place = Place.TARGET
## Segundos desde o começo da ação.
@export var start: float

@export_group("Som")
@export var sound: AudioStream
## Em decibéis. 0 é o volume em que o som foi gravado.
@export var volume: float
## Toca em cada cópia da peça, e não só na primeira.
@export var repeats_sound: bool

@export_group("Desenho")
## Folha horizontal. Sem ela, a peça é só som, luz, fagulhas ou tremor.
@export var sheet: Texture2D
@export var frames: int = 1
@export var fps: float = 16.0
## Quanto dura. Com 0, toca a folha uma vez.
@export var duration: float
## Quadro para onde volta ao repetir. Com -1, para no último.
@export var loop_from: int = -1
## Acima de 1, o desenho brilha.
@export var glow: float = 1.0
@export var is_flat: bool
## O pé do desenho fica no ponto, em vez do centro.
@export var stands: bool
## Desligue em desenhos com texto.
@export var is_mirrored: bool = true

@export_group("Posição")
## 0 = pés, 1 = topo da cabeça.
@export_range(0.0, 1.0) var anchor: float
## x positivo vai na direção do adversário.
@export var offset: Vector3
## Quanto anda enquanto dura.
@export var drift: Vector3
## Anda cada vez mais rápido, como quem cai.
@export var falls: bool
## Altura da curva no meio do caminho.
@export var arc: float
## Segundos até chegar ao tamanho normal.
@export var grow_in: float

@export_group("Cópias")
@export var copies: int = 1
@export var interval: float
## Sorteio da posição de cada cópia, para cada lado.
@export var spread: Vector3

@export_group("Impacto")
@export var light_color: Color = Color.WHITE
@export var light_energy: float
@export var shake: float
@export var sparks: int
@export var spark_color: Color = Color.WHITE
@export var spark_speed: float = 5.0


## Quanto tempo o desenho fica na tela.
func length() -> float:
	return duration if duration > 0.0 else frames / fps


func frame_at(age: float) -> int:
	var frame: int = int(age * fps)
	if frame < frames:
		return frame
	return frames - 1 if loop_from < 0 else loop_from + (frame - loop_from) % (frames - loop_from)
