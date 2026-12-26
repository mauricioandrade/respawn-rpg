class_name ExaminePoint
extends Marker3D
## Lugar que o herói pode examinar ou usar quando chega perto.

## Só sem data: a cena decide o que acontece.
signal used

## O que o herói comenta. Vazio: o ponto emite used.
@export var data: ExamineData
## O verbo no aviso sobre a cabeça do herói.
@export var action: String = "Examinar"
@export var radius: float = 2.2

var is_active: bool = true


## O mais perto que está ao alcance, ou null.
static func nearest(points: Array[ExaminePoint], place: Vector3) -> ExaminePoint:
	var best: ExaminePoint = null
	var best_distance: float = INF
	for point: ExaminePoint in points:
		var distance: float = point.global_position.distance_to(place)
		if point.is_active and distance <= point.radius and distance < best_distance:
			best = point
			best_distance = distance
	return best
