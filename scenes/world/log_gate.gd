class_name LogGate
extends RouteGate
## Tronco caído no caminho. Dois cortes, e o pedaço do meio rola para fora.

const ROLL_SOUND: AudioStream = preload("res://assets/sons/mundo/arrasta.wav")
const STROKES: int = 3
const STROKE_SECONDS: float = 0.42
const DUST_FRAMES: int = 11
const DROP_SECONDS: float = 0.25
const ROLL_SECONDS: float = 0.8

@export var dust: Texture2D


func _play_opening() -> void:
	for cut: Node3D in $Cuts.get_children():
		for i: int in STROKES:
			($Saw as AudioStreamPlayer).play()
			_puff(cut.position)
			var shake: Tween = create_tween()
			shake.tween_property($Trunk, "position:y", -0.05, STROKE_SECONDS / 2.0)
			shake.tween_property($Trunk, "position:y", 0.0, STROKE_SECONDS / 2.0)
			await shake.finished
		cut.show()
	var middle: Node3D = $Trunk/Middle
	await create_tween().tween_property(middle, "position:y", -0.12, DROP_SECONDS).as_relative().finished
	AudioBus.play(ROLL_SOUND)
	var roll: Tween = create_tween().set_parallel().set_ease(Tween.EASE_IN_OUT).set_trans(Tween.TRANS_SINE)
	roll.tween_property(middle, "position", ($Rolled as Node3D).position, ROLL_SECONDS)
	roll.tween_property(middle, "rotation:x", TAU, ROLL_SECONDS)
	await roll.finished
	# Uma volta inteira: some da conta, para ficar igual a quem já entra com o caminho aberto.
	middle.rotation.x = 0.0


func _show_open() -> void:
	($Trunk/Middle as Node3D).position = ($Rolled as Node3D).position
	for cut: Node3D in $Cuts.get_children():
		cut.show()


## Serragem voando do corte.
func _puff(place: Vector3) -> void:
	var puff := Sprite3D.new()
	puff.texture = dust
	puff.hframes = DUST_FRAMES
	puff.pixel_size = BattleUnit.PIXEL_SIZE
	puff.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	puff.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	puff.position = place + Vector3(0.0, 0.4, 0.9)
	add_child(puff)
	var tween: Tween = create_tween()
	tween.tween_property(puff, "frame", DUST_FRAMES - 1, STROKE_SECONDS)
	tween.tween_callback(puff.queue_free)
