class_name BestiaryPageData
extends Resource
## Uma página do livro de criaturas. Um .tres por criatura em data/bestiary/.
## Guarda só o id da ficha de inimigo: carregar as de todas traria os desenhos e as músicas do jogo inteiro.

@export var id: StringName
@export var display_name: String
@export var region: String
@export_multiline var description: String
@export var icon: Texture2D
## Lutas em que ela aparece.
@export var encounters: Array[StringName] = []
## Ficha em data/enemies/.
@export var enemy: StringName
## Para quem muda conforme o herói, como o Rival. Chave: id do herói. Entra no lugar de enemy.
@export var hero_enemies: Dictionary[StringName, StringName] = {}

@export_group("Comentário")
@export var commenter: StringName
@export_multiline var comment: String


## Todas as fichas que contam para esta página.
func enemies() -> Array[StringName]:
	if hero_enemies.is_empty():
		return [enemy]
	return hero_enemies.values()


## A ficha que este herói enfrenta. Vazio: ele nunca enfrenta esta criatura.
func enemy_for(hero_id: StringName) -> StringName:
	return enemy if hero_enemies.is_empty() else hero_enemies.get(hero_id, &"")
