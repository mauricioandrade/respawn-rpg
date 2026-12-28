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
