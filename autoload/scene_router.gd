extends CanvasLayer
## Troca de sala e entrada em batalha com um fade curto.
## O jogo fica pausado até a cena nova estar pronta.

signal _change_finished

const FADE_SECONDS: float = 0.25
## Ponto de chegada ao lado da fogueira, em toda sala de acampamento.
const CAMP_SPAWN: StringName = &"Camp"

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
		var room: Room = get_tree().current_scene
		room.place_hero(spawn, facing)
		GameState.record_arrival(room_path, spawn)
		room.begin_visit()
	_change_scene(room_path, arrive)


## Cena que não é sala, como o prólogo. Nada é salvo ao chegar.
func go_to_scene(path: String) -> void:
	_change_scene(path, Callable())


func go_to_battle(request: BattleRequest) -> void:
	if _is_changing:
		return
	# Nova tentativa: a derrota de antes também conta.
	_judge(request)
	GameState.battle = request
	AudioBus.stop_music(FADE_SECONDS)
	_change_scene(request.stage, Callable())


## Volta ao ponto do mapa onde a luta começou.
func return_from_battle(outcome: Battle.Outcome) -> void:
	var request: BattleRequest = GameState.battle
	if outcome == Battle.Outcome.VICTORY:
		GameState.progress.clear(request.encounter_id)
		GameState.save()
	_judge(request)
	var arrive: Callable = func() -> void:
		(get_tree().current_scene as Room).resume_after_battle(request, outcome)
	_change_scene(request.room_path, arrive)


## Depois de perder: o último acampamento (ou a última chegada, antes de achar um),
## com a bolsa de antes da luta e a vida recuperada.
## Sem campanha, o começo da sala.
func return_after_defeat() -> void:
	_judge(GameState.battle)
	GameState.progress.recover(GameState.camp_heal_ratio())
	var camp: StringName = GameState.progress.camp
	if GameState.hero == null:
		_change_scene(GameState.battle.room_path, Callable())
	elif camp != &"":
		go_to_room(GameState.room_path(camp), CAMP_SPAWN, Facing.Direction.DOWN)
	else:
		go_to_room(GameState.last_room_path(), GameState.last_spawn(), Facing.Direction.DOWN)


# Cada luta é conferida uma vez só.
func _judge(request: BattleRequest) -> void:
	if request.report != null:
		GameState.judge_battle(request.report)
		request.report = null


## Use com await antes de oferecer uma escolha que muda de cena: durante a troca, outra troca é ignorada.
func settle() -> void:
	if _is_changing:
		await _change_finished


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
	_change_finished.emit()


func _fade_to(alpha: float) -> void:
	var tween: Tween = create_tween()
	tween.tween_property(_curtain, "modulate:a", alpha, FADE_SECONDS)
	await tween.finished
