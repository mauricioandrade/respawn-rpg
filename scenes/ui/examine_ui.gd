class_name ExamineUI
extends PixelCanvas
## Aviso de "examinar" sobre o herói e a caixa com o comentário dele.

const HEAD_HEIGHT: float = 4.2

var is_talking: bool = false

var _hero: Hero
var _camera: Camera3D
var _points: Array[ExaminePoint] = []
var _near: ExaminePoint

## Espaço para a moldura, dos dois lados do texto.
const PROMPT_MARGIN: float = 16.0

@onready var _prompt: Control = $Prompt
@onready var _prompt_label: Label = $Prompt/Label
@onready var _box: DialogueBox = $Box


func setup(hero: Hero, camera: Camera3D, points: Array[ExaminePoint]) -> void:
	_hero = hero
	_camera = camera
	_points = points


func _process(_delta: float) -> void:
	if _hero == null or is_talking:
		return
	# Ocupado com outra coisa (uma conversa), ele não examina nada.
	_near = null if _hero.is_busy() else ExaminePoint.nearest(_points, _hero.global_position)
	_prompt.visible = _near != null
	if _near != null:
		_prompt_label.text = Controls.text("{interact} %s") % _near.action
		_prompt.size.x = maxf(_prompt.custom_minimum_size.x, _prompt_label.get_minimum_size().x + PROMPT_MARGIN)
		var head: Vector3 = _hero.get_global_transform_interpolated().origin + Vector3.UP * HEAD_HEIGHT
		var place: Vector2 = (_camera.unproject_position(head) - offset) / scale
		_prompt.position = (place - Vector2(_prompt.size.x / 2.0, _prompt.size.y)).round()


func _unhandled_input(event: InputEvent) -> void:
	if not event.is_action_pressed("interact") or event.is_echo():
		return
	if not is_talking:
		if _near == null:
			return
		_open(_near)
	elif _box.advance():
		_close()
	get_viewport().set_input_as_handled()


func _open(point: ExaminePoint) -> void:
	# Dois toques no mesmo quadro: o primeiro já usou o ponto.
	_near = null
	if not point.is_active:
		return
	if point.data == null:
		_prompt.hide()
		_hero.stop_and_face(point.global_position)
		_hero.resume()
		point.used.emit()
		return
	var hero_data: HeroData = GameState.hero_or_default()
	is_talking = true
	_hero.stop_and_face(point.global_position)
	_prompt.hide()
	_box.show_hero(hero_data, _hero.wears_earth_clothes, point.data.line_for(hero_data.id))


func _close() -> void:
	is_talking = false
	_box.hide()
	_hero.resume()
