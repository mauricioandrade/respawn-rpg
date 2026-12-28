class_name BattleUnit
extends Node3D
## Sprite de quem está na luta. Só anima; não sabe regra nenhuma.

const PIXEL_SIZE: float = 1.0 / 24.0
const HERO_FRAMES: int = 9
const ENEMY_FRAMES: int = 6
## Largura do quadro comum. Quem é maior mantém mais distância no golpe.
const COMMON_WIDTH: int = 128
## Do pé do desenho até a borda de baixo do quadro.
const FOOT_MARGIN: int = 4
const IDLE_FRAMES: Array[int] = [0, 1]
const WINDUP_FRAME: int = 2
const STRIKE_FRAME: int = 3
const RECOVER_FRAME: int = 4
const HURT_FRAME: int = 5
## Só os heróis têm estes; os inimigos usam os quadros de ataque no lugar.
const CHANNEL_FRAMES: Array[int] = [6, 7]
const RELEASE_FRAME: int = 8
const IDLE_SECONDS: float = 0.5
const CHANNEL_SECONDS: float = 0.09
const DASH_SECONDS: float = 0.14
const LUNGE: float = 1.1
## Distância entre os dois no golpe, para um não cobrir o outro.
const CONTACT_GAP: float = 2.3
const HURT_SECONDS: float = 0.32
const DIVE_SECONDS: float = 0.35

## Altura do desenho em unidades do mundo, para pôr os avisos acima da cabeça.
var height: float = 4.0
## Para que lado ele ataca: 1 é direita, -1 é esquerda.
var forward: float = 1.0

## Quanto o corpo passa do tamanho comum para cada lado, em unidades do mundo.
var bulk: float = 0.0

var _sprite := Sprite3D.new()
var _time: float = 0.0
var _loop: Array[int] = IDLE_FRAMES
var _loop_seconds: float = IDLE_SECONDS
var _has_cast_frames: bool = false
var _tint: Color = Color.WHITE
var _statuses: Dictionary[StatusData, EffectSprite] = {}
var _motion: Tween


## faces_right diz para que lado a folha foi desenhada, e também para onde ele ataca.
func setup(sheet: Texture2D, faces_right: bool) -> void:
	forward = 1.0 if faces_right else -1.0
	_sprite.texture = sheet
	_sprite.hframes = ENEMY_FRAMES if faces_right else HERO_FRAMES
	_has_cast_frames = _sprite.hframes > RELEASE_FRAME
	_sprite.offset = foot_offset(sheet)
	_sprite.pixel_size = PIXEL_SIZE
	_sprite.shaded = true
	_sprite.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	_sprite.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	add_child(_sprite)
	var frame_size := Vector2i(sheet.get_width() / _sprite.hframes, sheet.get_height())
	bulk = maxf(0.0, (frame_size.x - COMMON_WIDTH) * 0.5 * PIXEL_SIZE)
	var used: Rect2i = sheet.get_image().get_region(Rect2i(Vector2i.ZERO, frame_size)).get_used_rect()
	height = (frame_size.y - FOOT_MARGIN - used.position.y) * PIXEL_SIZE
	_time = position.x


## Põe o pé do desenho no chão, seja qual for a altura da folha.
static func foot_offset(sheet: Texture2D) -> Vector2:
	return Vector2(0.0, sheet.get_height() * 0.5 - FOOT_MARGIN)


## Mesmos quadros com outro desenho.
func change_sheet(sheet: Texture2D) -> void:
	_sprite.texture = sheet


func _process(delta: float) -> void:
	_time += delta
	if not _loop.is_empty():
		_sprite.frame = _loop[int(absf(_time) / _loop_seconds) % _loop.size()]


## Ponto do corpo onde ele está agora: 0 = pés, 1 = topo da cabeça.
func point(ratio: float) -> Vector3:
	return position + _sprite.position + Vector3.UP * height * ratio


## Encosta no alvo em effect.hit_time e volta à guarda sozinho.
func strike(effect: EffectData, target: BattleUnit) -> void:
	var step := Vector3(LUNGE * forward, 0.0, 0.0)
	if effect.reach > 0.0:
		step = target.position - position
		step.x -= (CONTACT_GAP + bulk + target.bulk) * forward
		step = step * effect.reach + Vector3(0.0, 0.0, 0.25)
	# No pulo, o avanço ocupa mais tempo, para dar para ver a curva.
	var dash: float = DASH_SECONDS if effect.leap <= 0.0 else maxf(DASH_SECONDS, effect.hit_time * 0.5)
	_start_motion()
	_pose(WINDUP_FRAME)
	_motion.tween_property(_sprite, "position:x", -0.45 * forward, effect.hit_time - dash)
	_motion.tween_callback(_pose.bind(STRIKE_FRAME))
	_motion.tween_method(_dash.bind(_sprite.position, step, effect.leap), 0.0, 1.0, dash)
	_motion.tween_interval(0.2)
	_motion.tween_callback(_pose.bind(RECOVER_FRAME))
	_motion.tween_property(_sprite, "position", Vector3.ZERO, 0.22)
	_motion.tween_callback(_rest)


func cast(release_time: float) -> void:
	_start_motion()
	if _has_cast_frames:
		_loop = CHANNEL_FRAMES
		_loop_seconds = CHANNEL_SECONDS
	else:
		_pose(WINDUP_FRAME)
	_motion.tween_interval(release_time)
	_motion.tween_callback(_pose.bind(RELEASE_FRAME if _has_cast_frames else STRIKE_FRAME))
	_motion.tween_property(_sprite, "position:x", 0.35 * forward, 0.07)
	_motion.tween_interval(0.35)
	_motion.tween_property(_sprite, "position:x", 0.0, 0.15)
	_motion.tween_callback(_rest)


func hurt(is_big: bool = false) -> void:
	_start_motion()
	_pose(HURT_FRAME)
	_sprite.modulate = Color(2.6, 2.4, 2.4)
	_motion.tween_property(_sprite, "position:x", (-0.9 if is_big else -0.4) * forward, 0.07)
	_motion.tween_property(_sprite, "modulate", _tint, 0.12)
	_motion.tween_property(_sprite, "position:x", 0.0, HURT_SECONDS - 0.19)
	_motion.tween_callback(_rest)


## Some no chão. Os avisos continuam no lugar da cabeça.
func sink() -> void:
	_start_motion()
	_pose(WINDUP_FRAME)
	_motion.tween_property(_sprite, "scale", Vector3(1.0, 0.02, 1.0), DIVE_SECONDS).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_BACK)
	_motion.tween_callback(_sprite.hide)
	await _motion.finished


func rise() -> void:
	_start_motion()
	_sprite.position = Vector3.ZERO
	_sprite.modulate = _tint
	_sprite.show()
	_pose(STRIKE_FRAME)
	_motion.tween_property(_sprite, "scale", Vector3.ONE, DIVE_SECONDS).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)
	_motion.tween_callback(_rest)
	await _motion.finished


func add_status(status: StatusData) -> void:
	if _statuses.has(status):
		return
	var sprite: EffectSprite = null
	if status.loop != null:
		sprite = EffectSprite.new()
		add_child(sprite)
		sprite.setup(status.loop, status.loop.offset, status.loop.offset, forward, true)
	_statuses[status] = sprite
	_refresh_tint()


func has_status(id: StringName) -> bool:
	return _statuses.keys().any(func(status: StatusData) -> bool: return status.id == id)


func remove_status(status: StatusData) -> void:
	if _statuses.get(status) != null:
		_statuses[status].queue_free()
	_statuses.erase(status)
	_refresh_tint()


func _clear_statuses() -> void:
	for status: StatusData in _statuses.keys():
		remove_status(status)


# Com mais de um estado, a cor é a do último que chegou.
func _refresh_tint() -> void:
	_tint = Color.WHITE if _statuses.is_empty() else (_statuses.keys().back() as StatusData).tint
	_sprite.modulate = _tint


## Cai para trás e some; o herói caído fica no chão.
func fall(vanishes: bool) -> void:
	_clear_statuses()
	_start_motion()
	_pose(HURT_FRAME)
	_motion.tween_property(_sprite, "rotation:z", PI / 2.0 * forward, 0.35)
	if vanishes:
		_motion.tween_property(_sprite, "scale", Vector3.ONE * 0.01, 0.25)
		_motion.tween_callback(hide)
	await _motion.finished


# Um movimento novo interrompe a volta do anterior.
func _start_motion() -> void:
	if _motion != null:
		_motion.kill()
	_motion = create_tween()


func _pose(frame: int) -> void:
	_loop = []
	_sprite.frame = frame


func _rest() -> void:
	_loop = IDLE_FRAMES
	_loop_seconds = IDLE_SECONDS


func _dash(progress: float, from: Vector3, step: Vector3, leap: float) -> void:
	_sprite.position = from.lerp(step, progress) + Vector3.UP * leap * 4.0 * progress * (1.0 - progress)
