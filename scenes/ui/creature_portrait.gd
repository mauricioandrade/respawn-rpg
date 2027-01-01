class_name CreaturePortrait
extends Control
## O inimigo em pose de guarda, do tamanho em que aparece na luta. Quem ainda não foi vencido é só silhueta.

const BACK := Color("2d3357")
const GROUND := Color("1f2340")
const EDGE := Color("5a6592")
const SILHOUETTE := Color(0.05, 0.04, 0.09)
const GROUND_HEIGHT: float = 20.0
## Do pé do desenho até a borda de baixo do quadro.
const FOOT: float = 6.0

var _sheet: Texture2D
var _frames: FrameSet
var _is_open: bool = false
var _frame: int = 0
var _time: float = 0.0
# Meio do desenho no primeiro quadro: cauda e arma de um lado só não o tiram do lugar.
var _center: float = 0.0


func _ready() -> void:
	clip_contents = true


func show_creature(sheet: Texture2D, is_open: bool) -> void:
	_sheet = sheet
	_is_open = is_open
	_frames = FrameSet.of_enemy(sheet)
	_time = 0.0
	_frame = _frames.idle_frame(0.0)
	var used: Rect2i = sheet.get_image().get_region(Rect2i(_region().position, _region().size)).get_used_rect()
	_center = used.get_center().x
	queue_redraw()


func _process(delta: float) -> void:
	if _sheet == null or not is_visible_in_tree():
		return
	_time += delta
	var frame: int = _frames.idle_frame(_time)
	if frame != _frame:
		_frame = frame
		queue_redraw()


func _region() -> Rect2:
	var width: float = float(_sheet.get_width()) / _frames.count
	return Rect2(_frame * width, 0.0, width, _sheet.get_height())


func _draw() -> void:
	draw_rect(Rect2(Vector2.ZERO, size), BACK)
	draw_rect(Rect2(0.0, size.y - GROUND_HEIGHT, size.x, GROUND_HEIGHT), GROUND)
	if _sheet != null:
		var region: Rect2 = _region()
		var place := Vector2(size.x / 2.0 - _center, size.y - FOOT + BattleUnit.FOOT_MARGIN - region.size.y).floor()
		draw_texture_rect_region(_sheet, Rect2(place, region.size), region, Color.WHITE if _is_open else SILHOUETTE)
	draw_rect(Rect2(Vector2(0.5, 0.5), size - Vector2.ONE), EDGE, false, 1.0)
