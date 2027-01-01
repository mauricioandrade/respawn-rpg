class_name MoveList
extends Control
## Golpes de um inimigo, um por linha, com o mesmo símbolo e as mesmas cores da luta.
## Os que não cabem aparecem rolando.

const ROW: float = 12.0

const ARROW: float = 7.0

var _moves: Array[EnemyMoveData] = []
var _first: int = 0


func show_moves(moves: Array[EnemyMoveData]) -> void:
	_moves = moves
	_first = 0
	queue_redraw()


## Devolve true se a lista andou.
func scroll(step: int) -> bool:
	var first: int = clampi(_first + step, 0, maxi(0, _moves.size() - _rows()))
	if first == _first:
		return false
	_first = first
	queue_redraw()
	return true


func can_scroll() -> bool:
	return _moves.size() > _rows()


func _rows() -> int:
	return floori(size.y / ROW)


func text_of(move: EnemyMoveData) -> String:
	return "%s !" % move.display_name if move.is_heavy else move.display_name


func _draw() -> void:
	var font: Font = get_theme_default_font()
	for i: int in mini(_rows(), _moves.size() - _first):
		var move: EnemyMoveData = _moves[_first + i]
		var symbol := Rect2(move.kind() * EnemyPlate.SYMBOL, 0.0, EnemyPlate.SYMBOL, EnemyPlate.SYMBOL)
		draw_texture_rect_region(EnemyPlate.SYMBOLS, Rect2(0.0, i * ROW, EnemyPlate.SYMBOL, EnemyPlate.SYMBOL), symbol)
		var color: Color = EnemyPlate.HEAVY if move.is_heavy else EnemyPlate.NORMAL
		if move.is_spell():
			color = EnemyPlate.SPELL
		var place := Vector2(EnemyPlate.SYMBOL_ROOM + 2.0, i * ROW + 9.0)
		draw_string(font, place + Vector2.ONE, text_of(move), HORIZONTAL_ALIGNMENT_LEFT, -1, 8, EnemyPlate.INK)
		draw_string(font, place, text_of(move), HORIZONTAL_ALIGNMENT_LEFT, -1, 8, color)
	if _first > 0:
		_draw_arrow(0.0, -1.0)
	if _first + _rows() < _moves.size():
		_draw_arrow(size.y - ROW + 2.0, 1.0)


# Na beirada direita: há mais golpes para este lado.
func _draw_arrow(top: float, side: float) -> void:
	for i: int in 4:
		var row: float = float(i) if side > 0.0 else 3.0 - i
		draw_rect(Rect2(size.x - ARROW + i, top + row, ARROW - i * 2.0, 1.0), RowList.GOLD_LIGHT)
