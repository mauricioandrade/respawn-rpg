class_name Encounter
extends Area3D
## Grupo de inimigos visível no mapa. Encostou, começa a luta.

const START_SOUND: AudioStream = preload("res://assets/sons/mundo/encontro.wav")
## Folha de quem dorme.
const RESTING_FRAMES: int = 2
const RESTING_SECONDS: float = 0.45
const COOLDOWN_SECONDS: float = 2.5
## Quem anda junto não respira junto.
const IDLE_DELAY: float = 0.45
const BLINKS_PER_SECOND: float = 6.0
## Quem dorme ocupa lugar. Largura, altura e profundidade.
const BODY_SIZE := Vector3(5.0, 3.0, 1.4)

@export var id: StringName
@export var enemies: Array[EnemyData] = []
## Para quem muda conforme o herói, como o Rival. Chave: id do herói. Entra no lugar de enemies.
@export var hero_enemies: Dictionary[StringName, EnemyData] = {}
## Quanto ele anda para cada lado a partir do lugar em que foi posto. 0: espera parado.
@export var patrol_range: float = 1.5
@export var patrol_speed: float = 1.1
## Distância em que a luta começa.
@export var touch_radius: float = 1.1
## Conversa antes da primeira luta com ele.
@export var challenge: DialogueData

@export_group("Dormindo")
## Só luta quando o herói usa este ponto. Vazio: basta encostar.
@export var wake_point: ExaminePoint
## Folha de RESTING_FRAMES quadros, no lugar da de batalha.
@export var resting_sheet: Texture2D

var _origin: Vector3
var _time: float = 0.0
var _cooldown: float = 0.0
var _is_starting: bool = false
var _sprites: Array[Sprite3D] = []
var _frames: Array[FrameSet] = []


func _ready() -> void:
	if GameState.progress.is_cleared(id):
		if wake_point != null:
			wake_point.is_active = false
		queue_free()
		return
	_origin = position
	if wake_point != null:
		wake_point.used.connect(func() -> void: fight((owner as Room).hero))
	var shape := CylinderShape3D.new()
	shape.height = 2.0
	shape.radius = touch_radius
	($CollisionShape3D as CollisionShape3D).shape = shape
	if not hero_enemies.is_empty():
		enemies = [hero_enemies[GameState.hero_or_default().id]]
	if wake_point != null:
		_add_body()
	for i: int in enemies.size():
		_frames.append(FrameSet.of_enemy(enemies[i].battle_sheet))
		_sprites.append(_make_sprite(enemies[i], _frames[i], Vector3(-1.5 * i, 0.0, -0.8 * i)))


## Um tempo sem lutar, para o herói se afastar depois de fugir.
func rest() -> void:
	_cooldown = COOLDOWN_SECONDS


## way_out: a saída que ele guarda, quando a luta começa nela. O herói volta para antes dela.
func fight(hero: Hero, way_out: RoomExit = null) -> void:
	if _is_starting:
		return
	_is_starting = true
	var room := owner as Room
	var request := BattleRequest.new(enemies, room.scene_file_path, hero.global_position)
	request.encounter_id = id
	request.stage = room.battle_stage
	request.encounter_position = global_position if way_out == null else way_out.global_position
	request.is_at_exit = way_out != null
	var heard: StringName = StringName("%s_desafio" % id)
	if challenge != null and not GameState.progress.is_cleared(heard):
		await room.talk(challenge)
		GameState.progress.clear(heard)
	_is_starting = false
	rest()
	AudioBus.play(START_SOUND, 0.0, false)
	SceneRouter.go_to_battle(request)


func _physics_process(delta: float) -> void:
	_time += delta
	_cooldown = maxf(0.0, _cooldown - delta)
	var angle: float = _time * patrol_speed / maxf(patrol_range, 0.01)
	position.x = _origin.x + sin(angle) * patrol_range
	# Quem espera olha para a entrada da sala, à esquerda.
	var looks_left: bool = patrol_range <= 0.0 or cos(angle) < 0.0
	for i: int in _sprites.size():
		if resting_sheet != null:
			_sprites[i].frame = int(_time / RESTING_SECONDS) % RESTING_FRAMES
		else:
			_sprites[i].frame = _frames[i].idle_frame(_time + i * IDLE_DELAY)
		# A arte olha para a direita.
		_sprites[i].flip_h = looks_left
		_sprites[i].visible = _cooldown == 0.0 or int(_cooldown * BLINKS_PER_SECOND) % 2 == 0
	if _cooldown > 0.0 or not monitoring or wake_point != null:
		return
	for body: Node3D in get_overlapping_bodies():
		if body is Hero and not (body as Hero).is_busy():
			fight(body as Hero)
			return


func _add_body() -> void:
	var box := BoxShape3D.new()
	box.size = BODY_SIZE
	var shape := CollisionShape3D.new()
	shape.shape = box
	shape.position.y = BODY_SIZE.y * 0.5
	var body := StaticBody3D.new()
	body.add_child(shape)
	add_child(body)


func _make_sprite(enemy: EnemyData, frames: FrameSet, place: Vector3) -> Sprite3D:
	var sprite := Sprite3D.new()
	sprite.texture = resting_sheet if resting_sheet != null else enemy.battle_sheet
	sprite.hframes = RESTING_FRAMES if resting_sheet != null else frames.count
	sprite.offset = BattleUnit.foot_offset(sprite.texture)
	sprite.pixel_size = BattleUnit.PIXEL_SIZE
	sprite.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
	sprite.shaded = true
	sprite.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	sprite.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	sprite.position = place
	add_child(sprite)
	return sprite
