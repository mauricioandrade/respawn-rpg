class_name HeroData
extends Resource
## Ficha de um herói jogável. Um .tres por herói em data/heroes/.

@export var id: StringName
@export var display_name: String
@export var class_label: String
@export_multiline var tagline: String
@export var difficulty_label: String
## A arma antes da primeira forja, como a forja a descreve.
@export var plain_weapon: String

## Cena jogável da morte na Terra. Vazio: a campanha começa direto no salão do Deus.
@export_file("*.tscn") var prologue: String
## Sala em que ele acorda depois do salão. Todas levam à 1B.
@export var first_room: StringName

## O que ele sabe fazer no mapa. Abre as passagens que pedem a mesma coisa.
@export var map_ability: StringName

@export_group("Fala")
## Som e tom das letras enquanto ele fala.
@export var letter_sound: AudioStream = preload("res://assets/sons/mundo/letra.wav")
@export var letter_pitch: float = 1.0

@export_group("Arte")
@export var walk_sheet: Texture2D
## Caminhada com a roupa da Terra, usada nos prólogos.
@export var earth_sheet: Texture2D
## Folha de 6 quadros: 2 de guarda, 3 de ataque, 1 de dano.
@export var battle_sheet: Texture2D
@export var portrait: Texture2D
@export var earth_portrait: Texture2D
@export var accent: Color
@export var accent_light: Color

@export_group("Barras da seleção")
@export_range(0, 10) var life_bars: int
@export_range(0, 10) var magic_bars: int
@export_range(0, 10) var defense_bars: int

@export_group("Batalha")
@export var battle: HeroBattleData
@export var battle_lines: BattleLines


## path: o caminho da arma forjada. null: a arma de sempre.
func sheet_for(in_earth_clothes: bool, path: WeaponPathData = null) -> Texture2D:
	if in_earth_clothes:
		return earth_sheet
	return path.walk_sheet if path != null and path.walk_sheet != null else walk_sheet


func battle_sheet_for(path: WeaponPathData) -> Texture2D:
	return path.battle_sheet if path != null and path.battle_sheet != null else battle_sheet


func portrait_for(in_earth_clothes: bool) -> Texture2D:
	return earth_portrait if in_earth_clothes else portrait
