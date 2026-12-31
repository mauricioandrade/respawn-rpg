extends Node
## Bancada para ver as habilidades: abra esta cena e aperte F6.
## Os números trocam de herói. Já inclui as fusões e o que ele só aprende mais adiante.

const HEROES: Array[HeroData] = [
	preload("res://data/heroes/binga.tres"),
	preload("res://data/heroes/dodo.tres"),
	preload("res://data/heroes/daniel.tres"),
	preload("res://data/heroes/gustavo.tres"),
	preload("res://data/heroes/serginho.tres"),
	preload("res://data/heroes/rael.tres"),
	preload("res://data/heroes/mauricio.tres"),
	preload("res://data/heroes/anderson.tres"),
	preload("res://data/heroes/pedro.tres"),
]
const MODE: ModeData = preload("res://data/modes/aventura.tres")
const BATTLE: PackedScene = preload("res://scenes/battle/battle.tscn")
const DUMMY_LIFE: float = 900.0
const DUMMY_ATTACK: float = 6.0

# Estático para sobreviver ao recarregar da cena.
static var _chosen: int = 0

@export var enemies: Array[EnemyData] = []


func _ready() -> void:
	GameState.begin(_full_hero(HEROES[_chosen]), MODE)
	var dummies: Array[EnemyData] = []
	dummies.assign(enemies.map(_dummy))
	GameState.battle = BattleRequest.new(dummies, "", Vector3.ZERO)
	var scene: BattleScene = BATTLE.instantiate()
	scene.leave = func(_outcome: Battle.Outcome) -> void: _restart()
	scene.leave_defeated = _restart
	scene.teaches = false
	add_child(scene)


func _unhandled_key_input(event: InputEvent) -> void:
	var key := event as InputEventKey
	if key.pressed and key.keycode >= KEY_1 and key.keycode < KEY_1 + HEROES.size():
		_chosen = key.keycode - KEY_1
		_restart()


func _restart() -> void:
	get_tree().reload_current_scene()


func _full_hero(hero: HeroData) -> HeroData:
	var copy: HeroData = hero.duplicate()
	copy.battle = hero.battle.duplicate()
	copy.battle.skills = hero.battle.skills + hero.battle.later_skills
	for fusion: FusionData in hero.battle.fusions:
		copy.battle.skills.append(fusion.result)
	return copy


func _dummy(enemy: EnemyData) -> EnemyData:
	var copy: EnemyData = enemy.duplicate()
	copy.life = DUMMY_LIFE
	copy.attack = DUMMY_ATTACK
	return copy
