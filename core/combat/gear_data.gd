class_name GearData
extends Resource
## Peça única do vendedor: compra uma vez e vale até o fim da campanha. Um .tres por peça em data/gear/.

@export var id: StringName
@export var display_name: String
@export var description: String
@export var icon: Texture2D
@export var price: int

@export_group("O que muda")
## Quanto as moedas das lutas rendem.
@export var coin_multiplier: float = 1.0
## Espaços a mais na bolsa. O limite de cada item continua igual.
@export var bag_slots: int = 0
## Quanto do fogo do chão ainda machuca o herói.
@export var fire_multiplier: float = 1.0
## Soma na parte da vida que os itens de cura recuperam.
@export var item_life_bonus: float = 0.0
## Ao cair, ele levanta com esta parte da vida, e a peça acaba. Zero: não levanta.
@export var revive_ratio: float = 0.0
@export var effect: EffectData
