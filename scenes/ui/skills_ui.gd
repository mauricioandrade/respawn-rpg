class_name SkillsUI
extends PixelCanvas
## Habilidades que o herói sabe, quais ele leva para a luta e as fusões que faltam criar.

signal _closed(fusion: FusionData)

const UNKNOWN: String = "???"

var _skills: Array[SkillData] = []
var _fusions: Array[FusionData] = []

@onready var _portrait: TextureRect = $Panel/Portrait
@onready var _count: Label = $Panel/Count
@onready var _list: RowList = $Panel/List
@onready var _details: Label = $Panel/Details


func _ready() -> void:
	super()
	hide()
	_list.pointed.connect(_on_pointed)
	_list.chosen.connect(_on_chosen)
	_list.cancelled.connect(_close.bind(null))


## Use com await: devolve a fusão que o jogador quer criar, ou null quando ele volta.
func open(pointed_skill: SkillData = null) -> FusionData:
	_portrait.texture = GameState.hero_or_default().portrait
	show()
	_refresh(maxi(0, GameState.progress.known_skills().find(pointed_skill)))
	return await _closed


func _refresh(index: int) -> void:
	var progress: HeroProgress = GameState.progress
	_skills = progress.known_skills()
	_fusions = progress.open_fusions()
	_count.text = "Leva %d de %d" % [progress.stats.skills.size(), GameState.CONFIG.equipped_limit]
	var texts: Array[String] = []
	var enabled: Array[bool] = []
	for skill: SkillData in _skills:
		texts.append(("[x] " if progress.is_equipped(skill) else "[ ] ") + skill.display_name)
		enabled.append(progress.can_toggle(skill))
	for fusion: FusionData in _fusions:
		var is_ready: bool = progress.can_fuse(fusion)
		texts.append("Criar " + fusion.result.display_name if is_ready else _recipe(fusion))
		enabled.append(is_ready)
	texts.append("Voltar")
	enabled.append(true)
	_list.show_rows(texts, enabled, index)


func _on_pointed(index: int) -> void:
	var progress: HeroProgress = GameState.progress
	if index < _skills.size():
		var skill: SkillData = _skills[index]
		_details.text = SkillText.describe(skill, progress.stats.gauge)
		if not progress.can_toggle(skill):
			_details.text += "\nLeve pelo menos uma." if progress.is_equipped(skill) else "\nTire outra para levar esta."
	elif index < _skills.size() + _fusions.size():
		var fusion: FusionData = _fusions[index - _skills.size()]
		if progress.can_fuse(fusion):
			_details.text = "%s\n%s\nVocê não perde nenhuma das duas." % [
				_recipe(fusion), SkillText.describe(fusion.result, progress.stats.gauge)
			]
		else:
			_details.text = "Uma fusão. Ainda falta aprender algo."
	else:
		_details.text = "Volta para a fogueira."


func _on_chosen(index: int) -> void:
	if index < _skills.size():
		GameState.progress.toggle(_skills[index])
		_refresh(index)
	elif index < _skills.size() + _fusions.size():
		_close(_fusions[index - _skills.size()])
	else:
		_close(null)


## O que ele ainda não sabe aparece como ???.
func _recipe(fusion: FusionData) -> String:
	var known: Array[SkillData] = GameState.progress.known_skills()
	return "%s + %s" % [
		fusion.first.display_name if fusion.first in known else UNKNOWN,
		fusion.second.display_name if fusion.second in known else UNKNOWN,
	]


func _close(fusion: FusionData) -> void:
	hide()
	_closed.emit(fusion)
