class_name CampaignConfig
extends Resource
## Números da campanha entre as batalhas. Os valores ficam em data/campaign_config.tres.

@export_group("Começo")
@export var starting_coins: int
@export var starting_items: Dictionary[ItemData, int] = {}
## Todos os itens do jogo, para o save achar cada um pelo id.
@export var items: Array[ItemData] = []
@export var meals: Array[MealData] = []
@export var gear: Array[GearData] = []
## Quantos itens cabem na bolsa, somando todos.
@export var bag_slots: int
## Preço de cada costura na lembrança, em ordem.
@export var stitch_prices: Array[int] = []
@export var forge: ForgeConfig
@export var tree: SkillTreeConfig

## Todas as lembranças da Terra, na ordem da lista da fogueira.
@export var keepsakes: Array[KeepsakeData] = []

## Quem precisa zerar o jogo para o final verdadeiro abrir.
@export var heroes_to_finish: Array[StringName] = []

## Quantas habilidades o herói leva para a luta. O ataque simples não conta.
@export var equipped_limit: int

@export_group("Níveis")
## Experiência para sair de cada nível: a primeira posição leva do 1 ao 2.
@export var experience_needed: Array[int] = []
## Nível em que o herói tem exatamente os atributos da ficha dele.
@export var reference_level: int
## Parte dos atributos da ficha que o herói tem no nível 1 (0.8 = 80%).
@export var first_level_ratio: float

@export_group("Recompensa")
## Quantos níveis o inimigo pode estar abaixo do herói sem render menos.
@export var level_gap: int
## Parte da experiência que sobra para cada nível além disso.
@export var gap_multiplier: float
## Parte da vida e da magia máximas que volta depois de vencer.
@export var victory_life_ratio: float
@export var victory_magic_ratio: float


func max_level() -> int:
	return experience_needed.size() + 1


## Quanto dos atributos da ficha o herói tem neste nível.
func stat_ratio(level: int) -> float:
	return 1.0 + (1.0 - first_level_ratio) * (level - reference_level) / (reference_level - 1.0)


func experience_from(enemy: EnemyData, hero_level: int) -> int:
	var extra_gap: int = maxi(0, hero_level - enemy.level - level_gap)
	return roundi(enemy.experience * pow(gap_multiplier, extra_gap))


func item_by_id(id: StringName) -> ItemData:
	for item: ItemData in items:
		if item.id == id:
			return item
	return null


func meal_by_id(id: StringName) -> MealData:
	for meal: MealData in meals:
		if meal.id == id:
			return meal
	return null


func keepsake_by_id(id: StringName) -> KeepsakeData:
	for keepsake: KeepsakeData in keepsakes:
		if keepsake.id == id:
			return keepsake
	return null
