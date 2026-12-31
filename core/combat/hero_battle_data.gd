class_name HeroBattleData
extends Resource
## Atributos e habilidades de batalha de um herói.

@export var life: float
@export var magic: int
@export var attack: float
@export var defense: float
@export var basic_attack: SkillData
@export var skills: Array[SkillData] = []
## Já prontas, mas que ele só aprende mais adiante na campanha.
@export var later_skills: Array[SkillData] = []
@export var fusions: Array[FusionData] = []
## Vazio para quem só usa magia.
@export var gauge: GaugeData
## Só para quem atira. Vazio: os golpes acertam sempre.
@export var aim: AimData
## Só para quem acumula marcas no inimigo.
@export var marks: MarkData
## Só para quem mistura tintas.
@export var lab: LabData
## Só para quem luta com cartas.
@export var deck: DeckData
## A lembrança que ele leva. Quem põe é o progresso, não a ficha. null: nenhuma.
@export var keepsake: KeepsakeData
## A marmita que ainda está valendo. null: nenhuma.
@export var meal: MealData
## As peças do vendedor que ele tem.
@export var gear: Array[GearData] = []
## O que a arma pode virar na forja.
@export var weapon_paths: Array[WeaponPathData] = []
## Como a arma está hoje. Quem põe é o progresso. null: a de sempre.
@export var weapon: WeaponData
## Os ramos da árvore de habilidades.
@export var tree_branches: Array[TreeBranchData] = []
## Os nós que ele acendeu. Quem põe é o progresso.
@export var tree_nodes: Array[TreeNodeData] = []
## O golpe das cartas que a árvore melhorou. As outras seguem com o delas.
@export var card_skills: Dictionary[CardData, SkillData] = {}


## O golpe que esta carta dá na mão dele.
func card_skill(card: CardData) -> SkillData:
	return card_skills.get(card, card.skill)


## O que as peças somam na cura dos itens.
func item_life_bonus() -> float:
	return gear.reduce(func(total: float, piece: GearData) -> float: return total + piece.item_life_bonus, 0.0)
