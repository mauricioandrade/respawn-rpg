class_name SkillTreeConfig
extends Resource
## Pontos e custos da árvore. Os valores ficam em data/tree/arvore.tres.

## De quantos em quantos níveis vem um ponto.
@export var levels_per_point: int
## Custo de cada nó do ramo, em ordem.
@export var node_costs: Array[int] = []


func points_at(level: int) -> int:
	return level / levels_per_point


## Quanto custam os primeiros nós de um ramo.
func cost_of_first(count: int) -> int:
	return node_costs.slice(0, count).reduce(func(total: int, cost: int) -> int: return total + cost, 0)
