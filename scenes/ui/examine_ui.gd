class_name ExamineUI
extends PixelCanvas
## Aviso de "examinar" sobre o herói e a caixa com o comentário dele.

const LETTERS_PER_SECOND: float = 45.0
const HEAD_HEIGHT: float = 4.2
const DEFAULT_HERO: HeroData = preload("res://data/heroes/binga.tres")

var is_talking: bool = false

var _hero: Hero
var _camera: Camera3D
var _points: Array[ExaminePoint] = []
var _near: ExaminePoint
var _letters: float = 0.0

@onready var _prompt: Control = $Prompt
@onready var _box: Control = $Box
@onready var _portrait: TextureRect = $Box/Portrait
@onready var _name: Label = $Box/HeroName
@onready var _text: Label = $Box/Text


func setup(hero: Hero, camera: Camera3D, points: Array[ExaminePoint]) -> void:
	_hero = hero
	_camera = camera
	_points = points


func _process(delta: float) -> void:
	if _hero == null:
		return
	if is_talking:
		_letters += LETTERS_PER_SECOND * delta
		_text.visible_characters = mini(int(_letters), _text.text.length())
		return
	_near = ExaminePoint.nearest(_points, _hero.global_position)
	_prompt.visible = _near != null
	if _near != null:
		var head: Vector3 = _hero.get_global_transform_interpolated().origin + Vector3.UP * HEAD_HEIGHT
		var place: Vector2 = (_camera.unproject_position(head) - offset) / scale
		_prompt.position = (place - Vector2(_prompt.size.x / 2.0, _prompt.size.y)).round()


func _unhandled_input(event: InputEvent) -> void:
	if not event.is_action_pressed("interact") or event.is_echo():
		return
	if not is_talking:
		if _near != null:
			_open(_near)
	elif _text.visible_characters < _text.text.length():
		_letters = _text.text.length()
	else:
		_close()
	get_viewport().set_input_as_handled()


func _open(point: ExaminePoint) -> void:
	var hero_data: HeroData = GameState.hero if GameState.hero != null else DEFAULT_HERO
	is_talking = true
	_letters = 0.0
	_hero.stop_and_face(point.global_position)
	_portrait.texture = hero_data.portrait
	_name.text = hero_data.display_name
	_text.text = point.data.line_for(hero_data.id)
	_text.visible_characters = 0
	_prompt.hide()
	_box.show()


func _close() -> void:
	is_talking = false
	_box.hide()
	_hero.resume()
