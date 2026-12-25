class_name ExaminePoint
extends Marker3D
## Lugar que o herói pode examinar quando chega perto.

@export var data: ExamineData
@export var radius: float = 2.2


## O mais perto que está ao alcance, ou null.
static func nearest(points: Array[ExaminePoint], place: Vector3) -> ExaminePoint:
	var best: ExaminePoint = null
	var best_distance: float = INF
	for point: ExaminePoint in points:
		var distance: float = point.global_position.distance_to(place)
		if distance <= point.radius and distance < best_distance:
			best = point
			best_distance = distance
	return best
