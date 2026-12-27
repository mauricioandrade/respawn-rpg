class_name Encounter
extends Area3D
## Grupo de inimigos visível no mapa. Encostou, começa a luta.

const START_SOUND: AudioStream = preload("res://assets/sons/mundo/encontro.wav")
const IDLE_FRAMES: int = 2
const IDLE_SECONDS: float = 0.45
const COOLDOWN_SECONDS: float = 2.5
const BLINKS_PER_SECOND: float = 6.0
const PIXEL_SIZE: float = 1.0 / 24.0

@export var id: StringName
@export var enemies: Array[EnemyData] = []
## Para quem muda conforme o herói, como o Rival. Chave: id do herói. Entra no lugar de enemies.
@export var hero_enemies: Dictionary[StringName, EnemyData] = {}
## Quanto ele anda para cada lado a partir do lugar em que foi posto. 0: espera parado.
@export var patrol_range: float = 1.5
@export var patrol_speed: float = 1.1

var _origin: Vector3
var _time: float = 0.0
var _cooldown: float = 0.0
var _sprites: Array[Sprite3D] = []


func _ready() -> void:
	if GameState.progress.is_cleared(id):
		queue_free()
		return
	_origin = position
	if not hero_enemies.is_empty():
		enemies = [hero_enemies[GameState.hero_or_default().id]]
	for i: int in enemies.size():
		_sprites.append(_make_sprite(enemies[i], Vector3(-1.5 * i, 0.0, -0.8 * i)))


## Um tempo sem lutar, para o herói se afastar depois de fugir.
func rest() -> void:
	_cooldown = COOLDOWN_SECONDS


func _physics_process(delta: float) -> void:
	_time += delta
	_cooldown = maxf(0.0, _cooldown - delta)
	var angle: float = _time * patrol_speed / maxf(patrol_range, 0.01)
	position.x = _origin.x + sin(angle) * patrol_range
	# Quem espera olha para a entrada da sala, à esquerda.
	var looks_left: bool = patrol_range <= 0.0 or cos(angle) < 0.0
	for i: int in _sprites.size():
		_sprites[i].frame = int(_time / IDLE_SECONDS + i) % IDLE_FRAMES
		# A arte olha para a direita.
		_sprites[i].flip_h = looks_left
		_sprites[i].visible = _cooldown == 0.0 or int(_cooldown * BLINKS_PER_SECOND) % 2 == 0
	if _cooldown > 0.0 or not monitoring:
		return
	for body: Node3D in get_overlapping_bodies():
		if body is Hero and not (body as Hero).is_busy():
			_start_battle(body as Hero)
			return


func _start_battle(hero: Hero) -> void:
	var request := BattleRequest.new(enemies, owner.scene_file_path, hero.global_position)
	request.encounter_id = id
	request.stage = (owner as Room).battle_stage
	request.encounter_position = global_position
	rest()
	AudioBus.play(START_SOUND, 0.0, false)
	SceneRouter.go_to_battle(request)


func _make_sprite(enemy: EnemyData, place: Vector3) -> Sprite3D:
	var sprite := Sprite3D.new()
	sprite.texture = enemy.battle_sheet
	sprite.hframes = 6
	sprite.offset = Vector2(0, 44)
	sprite.pixel_size = PIXEL_SIZE
	sprite.billboard = BaseMaterial3D.BILLBOARD_FIXED_Y
	sprite.shaded = true
	sprite.alpha_cut = SpriteBase3D.ALPHA_CUT_DISCARD
	sprite.texture_filter = BaseMaterial3D.TEXTURE_FILTER_NEAREST
	sprite.position = place
	add_child(sprite)
	return sprite
