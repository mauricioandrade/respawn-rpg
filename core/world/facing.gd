class_name Facing
extends RefCounted
## Direção para onde o personagem olha. O valor é a linha na folha de caminhada.

enum Direction { DOWN, LEFT, RIGHT, UP }

const DIAGONAL_BIAS: float = 0.9


## x positivo é direita, y positivo é para perto da câmera.
## Na diagonal, a vista de lado ganha. Sem movimento, mantém a direção atual.
static func from_movement(movement: Vector2, current: Direction) -> Direction:
	if movement.is_zero_approx():
		return current
	if absf(movement.x) > absf(movement.y) * DIAGONAL_BIAS:
		return Direction.LEFT if movement.x < 0.0 else Direction.RIGHT
	return Direction.UP if movement.y < 0.0 else Direction.DOWN
