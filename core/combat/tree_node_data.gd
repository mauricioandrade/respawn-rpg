class_name TreeNodeData
extends Resource
## Um nó da árvore de habilidades: o que ele melhora no herói.

enum BoostAfter {
	NONE,
	HIDING, ## ele se escondeu
	SEQUENCE, ## fechou três cartas de cores diferentes
	CROOKED, ## a flecha saiu torta; só vale para a certa que vier logo depois
}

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

## Mudanças na ficha do herói, e não em uma habilidade: "gauge:maximum" é o tamanho da barra.
@export var sheet_changes: Array[SkillChange] = []

@export_group("O tempo todo")
## Soma na magia máxima.
@export var magic_change: int = 0
## Parte do dano a menos que passa quando ele defende (0.05 = 5%).
@export var defend_cut: float = 0.0
## Pontos que defender rende na hora com a barra vazia. O primeiro golpe do turno não paga de novo.
@export var gauge_when_defending: int = 0
## A barra cheia tira uma ação do próximo turno, e não o turno todo.
@export var full_gauge_costs_action: bool = false
## Quando a barra cheia cobra em vida, quem cobra também bate no inimigo, com esta força. 0: não bate.
@export var charge_power: float = 0.0
## Com menos do que isto na barra, os golpes doem low_gauge_taken do normal (0.92 = 8% a menos).
@export var low_gauge: int = 0
@export var low_gauge_taken: float = 1.0
## O estado que um golpe consome serve para mais um, com este multiplicador. 0: serve só para o primeiro.
@export var second_consumed_multiplier: float = 0.0
## Quem tem pelo menos estas marcas bate heavy_marks_hit do normal.
@export var heavy_marks: int = 0
@export var heavy_marks_hit: float = 1.0
## Golpe que gasta tinta, quando é diferente do anterior que gastou.
@export var mixed_ink_multiplier: float = 1.0
## A dose que passaria do limite só tira a mais antiga, sem perder a ação.
@export var sheds_oldest_dose: bool = false

@export_group("Golpe seguinte")
## Depois disto, o próximo golpe sai mais forte.
@export var boost_after: BoostAfter = BoostAfter.NONE
@export var boost_multiplier: float = 1.0
## Aparece no herói enquanto o golpe mais forte espera. Vazio: a mira já mostra.
@export var boost_status: StringName

@export_group("Uma vez por luta")
## A primeira vez que ele usa esta habilidade não gasta ação.
@export var free_first_skill: SkillData
## A primeira vez que ela consome um estado de cada alvo, o estado fica.
@export var sparing_skill: SkillData
## Ao cair abaixo desta parte da vida, ele cura second_wind_heal e enche a barra. 0: não acontece.
@export var second_wind_life: float = 0.0
@export var second_wind_heal: float = 0.0
## Magia que volta na primeira vez que um inimigo perde a vez.
@export var magic_on_first_skip: int = 0


func title() -> String:
	return short_name if short_name != "" else display_name
