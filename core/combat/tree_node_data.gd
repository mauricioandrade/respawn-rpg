class_name TreeNodeData
extends Resource
## Um nó da árvore de habilidades: o que ele melhora no herói.

@export var display_name: String
## Cabe ao lado do ícone. Vazio: usa o nome inteiro.
@export var short_name: String
@export var icon: Texture2D
## O que o jogador lê: como é antes e depois de acender.
@export var before: String
@export var after: String
## Só acende para quem sabe esta. Vazio: qualquer um.
@export var needed_skill: SkillData
@export var changes: Array[SkillChange] = []

@export_group("O tempo todo")
## Soma na magia máxima.
@export var magic_change: int = 0
## Parte do dano a menos que passa quando ele defende (0.05 = 5%).
@export var defend_cut: float = 0.0
## Pontos que defender rende na hora com a barra vazia. O primeiro golpe do turno não paga de novo.
@export var gauge_when_defending: int = 0
## A barra cheia tira uma ação do próximo turno, e não o turno todo.
@export var full_gauge_costs_action: bool = false

@export_group("Uma vez por luta")
## A primeira vez que ele usa esta habilidade não gasta ação.
@export var free_first_skill: SkillData
## A primeira vez que ela consome um estado de cada alvo, o estado fica.
@export var sparing_skill: SkillData


func title() -> String:
	return short_name if short_name != "" else display_name
