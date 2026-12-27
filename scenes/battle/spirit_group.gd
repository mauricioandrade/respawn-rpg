class_name SpiritGroup
extends Node3D
## Espíritos em campo: flutuam ao lado do herói, brilham com o Tilt e mergulham no alvo.

const SCALE: float = 1.4
const HOVER: float = 2.6
const DIVE_SECONDS: float = 0.2
const CALM_GLOW: float = 0.9
const FULL_GLOW: float = 2.3

var _spirits: Array[Sprite3D] = []
var _summons: Array[SummonData] = []
var _time: float = 0.0
var _glow: float = CALM_GLOW


func _process(delta: float) -> void:
	_time += delta
	for i: int in _spirits.size():
		_spirits[i].offset.y = 4.0 * sin(_time * 3.0 + i * 2.0)
		_spirits[i].modulate = _summons[i].tint * Color(_glow, _glow, _glow)


func add(summon: SummonData) -> void:
	var spirit := Sprite3D.new()
	spirit.texture = summon.sprite
	spirit.pixel_size = BattleUnit.PIXEL_SIZE * SCALE
	spirit.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	spirit.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	spirit.scale = Vector3.ONE * 0.05
	add_child(spirit)
	_spirits.append(spirit)
	_summons.append(summon)
	spirit.position = _home(_spirits.size() - 1) + Vector3.DOWN * 2.0
	_settle()


func remove(index: int) -> void:
	var gone: Sprite3D = _spirits.pop_at(index)
	_summons.remove_at(index)
	var leaving: Tween = gone.create_tween()
	leaving.tween_property(gone, "scale", Vector3(0.05, 2.2, 1.0), 0.2)
	leaving.tween_callback(gone.queue_free)
	_settle()


## O espírito que está na tela agora. As regras já podem estar alguns eventos à frente.
func summon_at(index: int) -> SummonData:
	return _summons[index]


## ratio é o quanto a barra do herói está cheia.
func set_power(ratio: float) -> void:
	_glow = lerpf(CALM_GLOW, FULL_GLOW, ratio)


## Mergulha até o ponto e volta sozinho.
func dive(index: int, place: Vector3) -> void:
	var spirit: Sprite3D = _spirits[index]
	var tween: Tween = spirit.create_tween().set_trans(Tween.TRANS_CUBIC)
	tween.tween_property(spirit, "position", place - position + Vector3(0.8, 0.0, 0.3), DIVE_SECONDS).set_ease(Tween.EASE_IN)
	tween.tween_interval(0.1)
	tween.tween_property(spirit, "position", _home(index), 0.3).set_ease(Tween.EASE_OUT)


func _settle() -> void:
	for i: int in _spirits.size():
		var arriving: Tween = _spirits[i].create_tween().set_parallel()
		arriving.set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
		arriving.tween_property(_spirits[i], "position", _home(i), 0.35)
		arriving.tween_property(_spirits[i], "scale", Vector3.ONE, 0.35)


func _home(index: int) -> Vector3:
	return Vector3(-1.9 - 0.3 * index, HOVER, 0.7 - 1.6 * index)
