class_name QueueStageData
extends Resource
## Um dos chefes da Fila dos Vencidos, refeito para quem já venceu o Rei.

@export var enemy: EnemyData
## Para quem muda conforme o herói, como o Rival. Chave: id do herói. Entra no lugar de enemy.
@export var hero_enemies: Dictionary[StringName, EnemyData] = {}
## Vida contra cada herói, medida com o dano dele.
@export var lives: Dictionary[StringName, float] = {}

@export_group("Força")
## Zero: a mesma da campanha.
@export var attack: float = 0.0
@export var defense: float = 0.0
@export var broken_defense: float = 0.0


func source_for(hero_id: StringName) -> EnemyData:
	return hero_enemies.get(hero_id, enemy)


func enemy_for(hero_id: StringName) -> EnemyData:
	var foe: EnemyData = source_for(hero_id).duplicate()
	foe.life = lives[hero_id]
	# A conversa de meio de luta é da campanha.
	foe.talk = null
	if attack > 0.0:
		foe.attack = attack
	if defense > 0.0:
		foe.defense = defense
	if broken_defense > 0.0:
		foe.broken_defense = broken_defense
	return foe
