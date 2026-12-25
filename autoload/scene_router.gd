extends CanvasLayer
## Troca de sala e entrada em batalha com um fade curto.
## O jogo fica pausado até a cena nova estar pronta.

const FADE_SECONDS: float = 0.25
const BATTLE_SCENE: String = "res://scenes/battle/battle.tscn"
const SELECTION_SCENE: String = "res://scenes/ui/hero_select.tscn"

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
	var arrive: Callable = func() -> void:
		(get_tree().current_scene as Room).place_hero(spawn, facing)
		GameState.record_arrival(room_path, spawn)
	_change_scene(room_path, arrive)


func go_to_battle(request: BattleRequest) -> void:
	if _is_changing:
		return
	GameState.battle = request
	_change_scene(BATTLE_SCENE, Callable())


## Volta ao ponto do mapa onde a luta começou.
func return_from_battle(outcome: Battle.Outcome) -> void:
	var request: BattleRequest = GameState.battle
	if outcome == Battle.Outcome.VICTORY and request.encounter_id != &"":
		GameState.defeated.append(request.encounter_id)
	var arrive: Callable = func() -> void:
		(get_tree().current_scene as Room).resume_after_battle(request, outcome)
	_change_scene(request.room_path, arrive)


## Depois de perder: último save ou, sem campanha, o começo da sala.
func return_to_last_save() -> void:
	var request: BattleRequest = GameState.battle
	GameState.defeated.clear()
	if GameState.hero == null:
		_change_scene(request.room_path, Callable())
		return
	var save: SaveResult = GameState.read_save(GameState.hero.id)
	if save.status == SaveResult.Status.OK:
		go_to_room(GameState.room_path(save.data.room_id), save.data.spawn, Facing.Direction.DOWN)
	else:
		_change_scene(SELECTION_SCENE, Callable())


func _change_scene(path: String, arrive: Callable) -> void:
	if _is_changing:
		return
	_is_changing = true
	get_tree().paused = true
	await _fade_to(1.0)
	var error: Error = get_tree().change_scene_to_file(path)
	if error == OK:
		await get_tree().scene_changed
		if arrive.is_valid():
			arrive.call()
	else:
		push_error("Não consegui abrir a cena %s: %s" % [path, error_string(error)])
	get_tree().paused = false
	await _fade_to(0.0)
	_is_changing = false


func _fade_to(alpha: float) -> void:
	var tween: Tween = create_tween()
	tween.tween_property(_curtain, "modulate:a", alpha, FADE_SECONDS)
	await tween.finished
