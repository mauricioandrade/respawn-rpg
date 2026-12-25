extends CanvasLayer
## Troca de sala com um fade curto. O jogo fica pausado até a sala nova estar pronta.

const FADE_SECONDS: float = 0.25

var _is_changing: bool = false
var _curtain := ColorRect.new()


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	layer = 100
	_curtain.color = Color.BLACK
	_curtain.modulate.a = 0.0
	_curtain.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_curtain.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(_curtain)


func go_to_room(room_path: String, spawn: StringName, facing: Facing.Direction) -> void:
	if _is_changing:
		return
	_is_changing = true
	get_tree().paused = true
	await _fade_to(1.0)
	var error: Error = get_tree().change_scene_to_file(room_path)
	if error == OK:
		await get_tree().scene_changed
		var room: Room = get_tree().current_scene
		room.place_hero(spawn, facing)
		GameState.record_arrival(room_path, spawn)
	else:
		push_error("Não consegui abrir a sala %s: %s" % [room_path, error_string(error)])
	get_tree().paused = false
	await _fade_to(0.0)
	_is_changing = false


func _fade_to(alpha: float) -> void:
	var tween: Tween = create_tween()
	tween.tween_property(_curtain, "modulate:a", alpha, FADE_SECONDS)
	await tween.finished
