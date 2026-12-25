class_name BattleUnit
extends Node3D
## Sprite de quem está na luta. Só anima; não sabe regra nenhuma.

const PIXEL_SIZE: float = 1.0 / 24.0
const FRAMES: int = 6
const WINDUP_FRAME: int = 2
const STRIKE_FRAME: int = 3
const RECOVER_FRAME: int = 4
const HURT_FRAME: int = 5
const IDLE_SECONDS: float = 0.5
const LUNGE: float = 1.1
const SOAKED_TINT := Color(0.6, 0.8, 1.25)

## Altura do desenho em unidades do mundo, para pôr os avisos acima da cabeça.
var height: float = 4.0

var _sprite := Sprite3D.new()
var _forward: float = 1.0
var _time: float = 0.0
var _is_idle: bool = true
var _tint: Color = Color.WHITE


## faces_right diz para que lado a folha foi desenhada, e também para onde ele ataca.
func setup(sheet: Texture2D, faces_right: bool) -> void:
	_forward = 1.0 if faces_right else -1.0
	_sprite.texture = sheet
	_sprite.hframes = FRAMES
	_sprite.offset = Vector2(0, 44)
	_sprite.pixel_size = PIXEL_SIZE
	_sprite.shaded = true
	_sprite.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	_sprite.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	add_child(_sprite)
	var frame_size := Vector2i(sheet.get_width() / FRAMES, sheet.get_height())
	var used: Rect2i = sheet.get_image().get_region(Rect2i(Vector2i.ZERO, frame_size)).get_used_rect()
	height = (92 - used.position.y) * PIXEL_SIZE
	_time = position.x


func _process(delta: float) -> void:
	_time += delta
	if _is_idle:
		_sprite.frame = int(absf(_time) / IDLE_SECONDS) % 2


## Termina no instante do golpe; a volta à guarda acontece em seguida, sozinha.
func strike() -> void:
	_is_idle = false
	_sprite.frame = WINDUP_FRAME
	var tween: Tween = create_tween()
	tween.tween_property(_sprite, "position:x", -0.3 * _forward, 0.22)
	tween.tween_callback(func() -> void: _sprite.frame = STRIKE_FRAME)
	tween.tween_property(_sprite, "position:x", LUNGE * _forward, 0.1)
	await tween.finished
	var back: Tween = create_tween()
	back.tween_interval(0.16)
	back.tween_callback(func() -> void: _sprite.frame = RECOVER_FRAME)
	back.tween_property(_sprite, "position:x", 0.0, 0.2)
	back.tween_callback(func() -> void: _is_idle = true)


func hurt() -> void:
	_is_idle = false
	_sprite.frame = HURT_FRAME
	_sprite.modulate = Color(2.2, 2.0, 2.0)
	var tween: Tween = create_tween()
	tween.tween_property(_sprite, "position:x", -0.35 * _forward, 0.06)
	tween.tween_property(_sprite, "modulate", _tint, 0.16)
	tween.tween_property(_sprite, "position:x", 0.0, 0.1)
	tween.tween_callback(func() -> void: _is_idle = true)
	await tween.finished


func glow(color: Color) -> void:
	_sprite.modulate = color * 1.8
	var tween: Tween = create_tween()
	tween.tween_property(_sprite, "modulate", _tint, 0.35)
	await tween.finished


func set_soaked(is_soaked: bool) -> void:
	_tint = SOAKED_TINT if is_soaked else Color.WHITE
	_sprite.modulate = _tint


## Cai para trás e some; o herói caído fica no chão.
func fall(vanishes: bool) -> void:
	_is_idle = false
	_sprite.frame = HURT_FRAME
	var tween: Tween = create_tween()
	tween.tween_property(_sprite, "rotation:z", PI / 2.0 * _forward, 0.35)
	if vanishes:
		tween.tween_property(_sprite, "scale", Vector3.ONE * 0.01, 0.25)
		tween.tween_callback(hide)
	await tween.finished
