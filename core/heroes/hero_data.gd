class_name HeroData
extends Resource
## Ficha de um herói jogável. Um .tres por herói em data/heroes/.

@export var id: StringName
@export var display_name: String
@export var class_label: String
@export_multiline var tagline: String
@export var difficulty_label: String

@export_group("Arte")
@export var walk_sheet: Texture2D
## Folha de 6 quadros: 2 de guarda, 3 de ataque, 1 de dano.
@export var battle_sheet: Texture2D
@export var portrait: Texture2D
@export var accent: Color
@export var accent_light: Color

@export_group("Barras da seleção")
@export_range(0, 10) var life_bars: int
@export_range(0, 10) var magic_bars: int
@export_range(0, 10) var defense_bars: int

@export_group("Batalha")
@export var battle: HeroBattleData
