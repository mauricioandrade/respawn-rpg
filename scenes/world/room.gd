class_name Room
extends Node3D
## Sala do mapa. Os pontos de chegada são os Marker3D dentro de Spawns.

## Depois da conversa que segue a vitória sobre o encontro closing_encounter.
signal closing_ended
## O herói chegou e a conversa da primeira visita, se havia, já passou.
signal visited
## Voltou de uma luta, seja qual for o resultado.
signal battle_ended(request: BattleRequest)

const STEP_BACK: float = 2.5
## Daqui para a frente de um lugar, um inimigo tapa a vista dele.
const IN_FRONT: float = 3.0
const TEST_BOSS: String = "res://data/enemies/javali_de_musgo.tres"

@export var hero: Hero
@export var camera: RoomCamera
## Conversa da primeira visita. O id marca no progresso que ela já passou.
@export var opening: DialogueData
@export var opening_id: StringName
## Conversa logo depois de vencer o encontro closing_encounter.
@export var closing: DialogueData
@export var closing_encounter: StringName
## Passo do herói no piso desta sala.
@export var step_sound: AudioStream = preload("res://assets/sons/mundo/passo_grama.wav")
## Salas com a mesma música: ela segue tocando de uma para a outra.
@export var music: AudioStream = preload("res://assets/musica/regiao_1.ogg")
## Som contínuo do lugar. Para nas lutas.
@export var ambience: AudioStream = preload("res://assets/sons/fundo/floresta.ogg")
## Cenário das lutas desta sala.
@export_file("*.tscn") var battle_stage: String = BattleRequest.DEFAULT_STAGE


func _ready() -> void:
	hero.step_sound = step_sound
	AudioBus.play_music(music, true)
	AudioBus.play_ambience(ambience)
	var points: Array[ExaminePoint] = []
	points.assign($ExaminePoints.get_children())
	($ExamineUI as ExamineUI).setup(hero, camera, points)


func _exit_tree() -> void:
	AudioBus.stop_ambience()


## Chamado quando o herói chega andando ou pelo save, com a sala já montada.
func begin_visit() -> void:
	if opening != null and not GameState.progress.is_cleared(opening_id):
		await talk(opening)
		GameState.progress.clear(opening_id)
		GameState.save()
	visited.emit()


## Use com await. O herói fica parado até o fim da conversa.
func talk(dialogue: DialogueData) -> void:
	hero.stop()
	await ($DialogueUI as DialogueUI).play(dialogue)
	hero.resume()


## Depois de mudar vida, moedas ou bolsa no mapa.
func refresh_status() -> void:
	($MapStatus as MapStatus).refresh()


## Tira da vista quem anda entre a câmera e um lugar, enquanto algo acontece nele.
func hide_foes_in_front_of(place: Vector3) -> void:
	for encounter: Encounter in $Encounters.get_children():
		encounter.visible = encounter.global_position.z < place.z + IN_FRONT


func show_foes() -> void:
	for encounter: Encounter in $Encounters.get_children():
		encounter.show()


func place_hero(spawn: StringName, facing: Facing.Direction) -> void:
	var marker: Marker3D = get_node_or_null("Spawns/%s" % spawn)
	if marker == null:
		push_warning("Ponto de chegada %s não existe em %s; usando o primeiro." % [spawn, name])
		marker = $Spawns.get_child(0)
	hero.global_position = marker.global_position
	hero.reset_physics_interpolation()
	hero.facing = facing
	camera.snap_to_target()


## Depois da luta. Quem fugiu volta um pouco afastado do inimigo,
## e quem lutou na saída volta para antes dela, para poder atravessar.
func resume_after_battle(request: BattleRequest, outcome: Battle.Outcome) -> void:
	hero.global_position = request.hero_position
	if outcome == Battle.Outcome.FLED or request.is_at_exit:
		var away: Vector3 = request.hero_position - request.encounter_position
		away.y = 0.0
		away = away.normalized() if away.length() > 0.1 else Vector3.LEFT
		# Para antes de qualquer obstáculo no caminho.
		hero.move_and_collide(away * STEP_BACK)
		for encounter: Encounter in $Encounters.get_children():
			encounter.rest()
	hero.reset_physics_interpolation()
	camera.snap_to_target()
	if outcome == Battle.Outcome.VICTORY and closing != null and request.encounter_id == closing_encounter:
		await talk(closing)
		closing_ended.emit()
	battle_ended.emit(request)


# Atalho de desenvolvimento: enfrenta o Javali com o herói e o modo atuais.
func _unhandled_key_input(event: InputEvent) -> void:
	var key := event as InputEventKey
	if OS.is_debug_build() and key.pressed and not key.echo and key.physical_keycode == KEY_F9:
		var boss: Array[EnemyData] = [load(TEST_BOSS)]
		SceneRouter.go_to_battle(BattleRequest.new(boss, scene_file_path, hero.global_position))
