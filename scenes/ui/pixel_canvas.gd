class_name PixelCanvas
extends CanvasLayer
## Interface desenhada em 480x270, ampliada por um número inteiro e centralizada na janela.

const DESIGN_SIZE := Vector2i(480, 270)


func _ready() -> void:
	get_viewport().size_changed.connect(_fit)
	_fit()


func _fit() -> void:
	var window: Vector2i = Vector2i(get_viewport().get_visible_rect().size)
	var factor: int = maxi(1, floori(minf(float(window.x) / DESIGN_SIZE.x, float(window.y) / DESIGN_SIZE.y)))
	scale = Vector2.ONE * factor
	offset = (Vector2(window - DESIGN_SIZE * factor) / 2.0).floor()
