class_name QueueData
extends Resource
## A Fila dos Vencidos: os chefes em ordem e onde fica a fogueira do meio.

@export var stages: Array[QueueStageData] = []
## Quantas vitórias até a fogueira.
@export var wins_to_camp: int
