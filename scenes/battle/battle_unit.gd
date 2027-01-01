class_name BattleUnit
extends Node3D
## Sprite de quem está na luta. Só anima; não sabe regra nenhuma.

## Hora da fumaça: quem tem queda desenhada só some depois de ficar um instante no chão.
signal vanishing

const PIXEL_SIZE: float = 1.0 / 24.0
## Largura do quadro comum. Quem é maior mantém mais distância no golpe.
const COMMON_WIDTH: int = 128
## Do pé do desenho até a borda de baixo do quadro.
const FOOT_MARGIN: int = 4
const CHANNEL_SECONDS: float = 0.09
## Depois do golpe e da magia, antes de voltar.
const FOLLOW_SECONDS: float = 0.2
const SETTLE_SECONDS: float = 0.35
## Vitória: a passagem para a pose e cada quadro dela.
const CHEER_START_SECONDS: float = 0.16
const CHEER_SECONDS: float = 0.2
const DASH_SECONDS: float = 0.14
const LUNGE: float = 1.1
## Distância entre os dois no golpe, para um não cobrir o outro.
const CONTACT_GAP: float = 2.3
const RECOVER_SECONDS: float = 0.22
const HURT_SECONDS: float = 0.32
## Queda desenhada: cada quadro, o tempo no chão e o sumiço.
const DEFEAT_FRAME_SECONDS: float = 0.16
const DEFEAT_REST_SECONDS: float = 0.55
## Tempo para a fumaça cobrir o corpo.
const SMOKE_SECONDS: float = 0.15
const VANISH_SECONDS: float = 0.25
const DIVE_SECONDS: float = 0.35

## Altura do desenho em unidades do mundo, para pôr os avisos acima da cabeça.
var height: float = 4.0
## Para que lado ele ataca: 1 é direita, -1 é esquerda.
var forward: float = 1.0

## Quanto o corpo passa do tamanho comum para cada lado, em unidades do mundo.
var bulk: float = 0.0

## Até onde a metade de cima do desenho parado vai, para a direita, em unidades do mundo.
## Rabo no chão não conta: a placa fica na altura da cabeça.
var reach: float = 0.0

var _sprite := Sprite3D.new()
var _time: float = 0.0
var _frames: FrameSet
var _loop: Array[int] = []
var _loop_seconds: float = 1.0
var _loop_start: float = 0.0
## A sequência toca uma vez e para no último quadro.
var _is_single: bool = false
var _tint: Color = Color.WHITE
var _statuses: Dictionary[StatusData, EffectSprite] = {}
var _motion: Tween


## faces_right diz para que lado a folha foi desenhada, e também para onde ele ataca.
func setup(sheet: Texture2D, faces_right: bool) -> void:
	forward = 1.0 if faces_right else -1.0
	_sprite.texture = sheet
	_frames = FrameSet.of_enemy(sheet) if faces_right else FrameSet.of_hero(sheet)
	_sprite.hframes = _frames.count
	_sprite.offset = foot_offset(sheet)
	_sprite.pixel_size = PIXEL_SIZE
	_sprite.shaded = true
	_sprite.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	_sprite.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	add_child(_sprite)
	var frame_size := Vector2i(sheet.get_width() / _sprite.hframes, sheet.get_height())
	bulk = maxf(0.0, (frame_size.x - COMMON_WIDTH) * 0.5 * PIXEL_SIZE)
	var image: Image = sheet.get_image()
	var used: Rect2i = image.get_region(Rect2i(Vector2i.ZERO, frame_size)).get_used_rect()
	var upper: Rect2i = image.get_region(Rect2i(0, 0, frame_size.x, frame_size.y / 2)).get_used_rect()
	height = (frame_size.y - FOOT_MARGIN - used.position.y) * PIXEL_SIZE
	reach = (upper.end.x - frame_size.x * 0.5) * PIXEL_SIZE
	_time = absf(position.x)
	_rest()


## Põe o pé do desenho no chão, seja qual for a altura da folha.
static func foot_offset(sheet: Texture2D) -> Vector2:
	return Vector2(0.0, sheet.get_height() * 0.5 - FOOT_MARGIN)


## Outro desenho para o mesmo inimigo, como o casco quebrado ou a etapa seguinte do chefe.
func change_sheet(sheet: Texture2D) -> void:
	_sprite.texture = sheet
	var frames := FrameSet.of_enemy(sheet)
	if frames.count != _frames.count:
		_frames = frames
		_sprite.frame = 0
		_sprite.hframes = frames.count
		_rest()


func _process(delta: float) -> void:
	_time += delta
	if _loop.is_empty():
		return
	var step: int = int((_time - _loop_start) / _loop_seconds)
	_sprite.frame = _loop[mini(step, _loop.size() - 1) if _is_single else step % _loop.size()]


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
	_play(_frames.windup, effect.hit_time - dash)
	_motion.tween_property(_sprite, "position:x", -0.45 * forward, effect.hit_time - dash)
	_motion.tween_callback(_pose.bind(_frames.strike))
	_motion.tween_method(_dash.bind(_sprite.position, step, effect.leap), 0.0, 1.0, dash)
	if not _frames.follow.is_empty():
		_motion.tween_callback(_play.bind(_frames.follow, FOLLOW_SECONDS))
	_motion.tween_interval(FOLLOW_SECONDS)
	_motion.tween_callback(_play.bind(_frames.recover, RECOVER_SECONDS))
	_motion.tween_property(_sprite, "position", Vector3.ZERO, RECOVER_SECONDS)
	_motion.tween_callback(_rest)


func cast(release_time: float) -> void:
	_start_motion()
	if _frames.channel.is_empty():
		_play(_frames.windup, release_time)
	else:
		_repeat(_frames.channel, CHANNEL_SECONDS)
	_motion.tween_interval(release_time)
	_motion.tween_callback(_pose.bind(_frames.release))
	_motion.tween_property(_sprite, "position:x", 0.35 * forward, 0.07)
	if not _frames.settle.is_empty():
		_motion.tween_callback(_play.bind(_frames.settle, SETTLE_SECONDS))
	_motion.tween_interval(SETTLE_SECONDS)
	_motion.tween_property(_sprite, "position:x", 0.0, 0.15)
	_motion.tween_callback(_rest)


func hurt(is_big: bool = false) -> void:
	_start_motion()
	_pose(_frames.hurt)
	_sprite.modulate = Color(2.6, 2.4, 2.4)
	_motion.tween_property(_sprite, "position:x", (-0.9 if is_big else -0.4) * forward, 0.07)
	_motion.tween_property(_sprite, "modulate", _tint, 0.12)
	_motion.tween_property(_sprite, "position:x", 0.0, HURT_SECONDS - 0.19)
	_motion.tween_callback(_rest)


## Fim de luta ganha. Quem não tem a pose desenhada continua em guarda.
func celebrate() -> void:
	if _frames.victory.is_empty():
		return
	_start_motion()
	_sprite.modulate = _tint
	_pose(_frames.victory[0])
	_motion.tween_property(_sprite, "position", Vector3.ZERO, CHEER_START_SECONDS)
	_motion.tween_callback(_repeat.bind(_frames.victory.slice(1), CHEER_SECONDS))


## Some no chão. Os avisos continuam no lugar da cabeça.
func sink() -> void:
	_start_motion()
	_pose(_frames.windup.back())
	_motion.tween_property(_sprite, "scale", Vector3(1.0, 0.02, 1.0), DIVE_SECONDS).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_BACK)
	_motion.tween_callback(_sprite.hide)
	await _motion.finished


func rise() -> void:
	_start_motion()
	_sprite.position = Vector3.ZERO
	_sprite.modulate = _tint
	_sprite.show()
	_pose(_frames.strike)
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
	if not _frames.defeat.is_empty():
		await _collapse(vanishes)
		return
	vanishing.emit()
	_pose(_frames.hurt)
	_motion.tween_property(_sprite, "rotation:z", PI / 2.0 * forward, 0.35)
	if vanishes:
		_motion.tween_property(_sprite, "scale", Vector3.ONE * 0.01, 0.25)
		_motion.tween_callback(hide)
	await _motion.finished


# Queda desenhada: fica um instante no chão e, se for inimigo, some rente a ele.
func _collapse(vanishes: bool) -> void:
	var seconds: float = DEFEAT_FRAME_SECONDS * _frames.defeat.size()
	_play(_frames.defeat, seconds)
	_sprite.modulate = _tint
	_motion.tween_property(_sprite, "position", Vector3.ZERO, seconds)
	_motion.tween_interval(DEFEAT_REST_SECONDS)
	if not vanishes:
		await _motion.finished
		return
	_motion.tween_callback(vanishing.emit)
	_motion.tween_interval(SMOKE_SECONDS)
	_motion.tween_property(_sprite, "scale", Vector3(1.0, 0.02, 1.0), VANISH_SECONDS)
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


# Toca uma vez, dividindo o tempo entre os quadros, e para no último.
func _play(frames: Array[int], seconds: float) -> void:
	_loop = frames
	_loop_seconds = maxf(seconds / frames.size(), 0.01)
	_loop_start = _time
	_is_single = true
	_sprite.frame = frames[0]


func _repeat(frames: Array[int], frame_seconds: float) -> void:
	_loop = frames
	_loop_seconds = frame_seconds
	_loop_start = 0.0
	_is_single = false


func _rest() -> void:
	_repeat(_frames.idle, _frames.idle_seconds)


func _dash(progress: float, from: Vector3, step: Vector3, leap: float) -> void:
	_sprite.position = from.lerp(step, progress) + Vector3.UP * leap * 4.0 * progress * (1.0 - progress)
