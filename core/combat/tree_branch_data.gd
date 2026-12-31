class_name TreeBranchData
extends Resource
## Um ramo da árvore de um herói. Um .tres por ramo em data/tree/.

@export var id: StringName
@export var display_name: String
@export var color: Color = Color.WHITE
## Na ordem em que acendem. O último é a Maestria.
@export var nodes: Array[TreeNodeData] = []
