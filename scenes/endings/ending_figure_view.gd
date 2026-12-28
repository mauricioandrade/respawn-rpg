class_name EndingFigureView
extends Sprite3D
## Desenha uma EndingFigure, com o pé no lugar dela.

var _figure: EndingFigure
var _time: float = 0.0


func setup(figure: EndingFigure) -> void:
	_figure = figure
	texture = figure.sheet
	hframes = figure.columns
	vframes = figure.rows
	offset = Vector2(0.0, figure.sheet.get_height() / float(figure.rows) / 2.0 - figure.foot)
	pixel_size = 1.0 / figure.pixels_per_unit
	billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
	shaded = true
	alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	flip_h = figure.is_flipped
	position = figure.position
	# Cada um começa em um ponto do balanço, para o grupo não respirar junto.
	_time = absf(figure.position.x)
	_show_frame()


func _process(delta: float) -> void:
	_time += delta
	_show_frame()


func _show_frame() -> void:
	if not _figure.sequence.is_empty():
		frame = _figure.sequence[int(_time / _figure.seconds_per_frame) % _figure.sequence.size()]
