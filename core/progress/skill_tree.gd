class_name SkillTree
extends RefCounted
## A árvore do herói: os nós acesos e os pontos que sobram.
## O ponto ganho não é guardado: sai do nível.

signal tree_changed

var _branches: Array[TreeBranchData]
var _config: SkillTreeConfig
var _level: int = 1
var _known: Array[SkillData] = []
# Quantos nós de cada ramo estão acesos, sempre do primeiro em diante.
var _lit: Dictionary[StringName, int] = {}


func _init(branches: Array[TreeBranchData], config: SkillTreeConfig) -> void:
	_branches = branches
	_config = config


## Quem chama é o progresso, quando o herói sobe de nível ou aprende algo.
func follow(level: int, known: Array[SkillData]) -> void:
	_level = level
	_known = known


func branches() -> Array[TreeBranchData]:
	return _branches


func points() -> int:
	var spent: int = 0
	for branch: TreeBranchData in _branches:
		spent += _config.cost_of_first(lit_in(branch))
	return maxi(0, _config.points_at(_level) - spent)


func lit_in(branch: TreeBranchData) -> int:
	return _lit.get(branch.id, 0)


## O próximo a acender no ramo. null: já está completo.
func next_node(branch: TreeBranchData) -> TreeNodeData:
	var lit: int = lit_in(branch)
	return branch.nodes[lit] if lit < branch.nodes.size() else null


func cost_of(branch: TreeBranchData, node: TreeNodeData) -> int:
	return _config.node_costs[branch.nodes.find(node)]


## Se ele já sabe a habilidade que o nó pede. Enquanto não sabe, a tela esconde o nome.
func is_revealed(node: TreeNodeData) -> bool:
	return node.needed_skill == null or node.needed_skill in _known


func can_light(branch: TreeBranchData) -> bool:
	if branch not in _branches:
		return false
	var node: TreeNodeData = next_node(branch)
	return node != null and is_revealed(node) and points() >= cost_of(branch, node)


func can_light_any() -> bool:
	return _branches.any(can_light)


## O ramo em que ele gastou mais pontos. null: nenhum nó aceso.
func leading_branch() -> TreeBranchData:
	var leader: TreeBranchData
	for branch: TreeBranchData in _branches:
		if lit_in(branch) > (lit_in(leader) if leader != null else 0):
			leader = branch
	return leader


## Acende o próximo nó do ramo.
func light(branch: TreeBranchData) -> void:
	if can_light(branch):
		_lit[branch.id] = lit_in(branch) + 1
		tree_changed.emit()


## Apaga tudo e devolve todos os pontos. É de graça.
func reset() -> void:
	_lit.clear()
	tree_changed.emit()


func magic_change() -> int:
	return lit_nodes().reduce(func(total: int, node: TreeNodeData) -> int: return total + node.magic_change, 0)


## A habilidade com tudo o que os nós acesos mudam nela. Sem nenhum, é ela mesma.
func improved(skill: SkillData) -> SkillData:
	if skill == null:
		return null
	var changes: Array[SkillChange] = []
	for node: TreeNodeData in lit_nodes():
		changes.append_array(node.changes.filter(func(change: SkillChange) -> bool: return change.skill == skill))
	var variants: Array[SkillData] = []
	variants.assign(skill.variants.map(improved))
	if changes.is_empty() and variants == skill.variants:
		return skill
	var copy: SkillData = skill.duplicate()
	copy.variants = variants
	for change: SkillChange in changes:
		change.apply_to(copy)
	return copy


## As cartas cujo golpe algum nó aceso muda.
func improved_cards(deck: DeckData) -> Dictionary[CardData, SkillData]:
	var cards: Dictionary[CardData, SkillData] = {}
	if deck != null:
		for card: CardData in deck.cards:
			if improved(card.skill) != card.skill:
				cards[card] = improved(card.skill)
	return cards


## Muda o que não é de uma habilidade, como o tamanho da barra. Recebe a cópia, nunca a ficha do arquivo.
func improve_sheet(copy: HeroBattleData) -> void:
	for node: TreeNodeData in lit_nodes():
		for change: SkillChange in node.sheet_changes:
			change.apply_to(copy)


func save_to(saved: ProgressSnapshot) -> void:
	saved.tree = _lit.duplicate()


## Vem depois de follow. O nó que os pontos ou as habilidades de hoje não alcançam fica apagado.
func restore(saved: ProgressSnapshot) -> void:
	_lit.clear()
	for branch: TreeBranchData in _branches:
		while lit_in(branch) < saved.tree.get(branch.id, 0) and can_light(branch):
			_lit[branch.id] = lit_in(branch) + 1


func lit_nodes() -> Array[TreeNodeData]:
	var nodes: Array[TreeNodeData] = []
	for branch: TreeBranchData in _branches:
		nodes.append_array(branch.nodes.slice(0, lit_in(branch)))
	return nodes
