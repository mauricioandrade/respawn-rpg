class_name WeaponForge
extends RefCounted
## A arma do herói na forja: caminho, nível, têmpera e o material que ainda sobra.
## O material ganho não é guardado: sai da lista de lutas vencidas.

signal weapon_changed

var path: WeaponPathData
var level: int = 0
var is_tempered: bool = false

var _paths: Array[WeaponPathData]
var _config: ForgeConfig
# A lista do progresso, e não uma cópia: a luta vencida já conta na hora.
var _cleared: Array[StringName]
var _spent_relics: int = 0


func _init(paths: Array[WeaponPathData], config: ForgeConfig, cleared: Array[StringName]) -> void:
	_paths = paths
	_config = config
	_cleared = cleared


func paths() -> Array[WeaponPathData]:
	return _paths


## null: a arma ainda é a de sempre.
func weapon() -> WeaponData:
	return path.at(level, is_tempered) if path != null else null


## Quanto ele tem para gastar. As relíquias valem todas igual: veja relics().
func amount_of(material: MaterialData) -> int:
	return maxi(0, _earned(material) - _used(material))


func relics() -> int:
	var earned: int = 0
	for material: MaterialData in _config.materials:
		if material.kind == MaterialData.Kind.RELIC:
			earned += _earned(material)
	return maxi(0, earned - _spent_relics)


## O que a próxima forja pede. null: a arma já está no último nível.
func next_step() -> ForgeStepData:
	return _config.steps[level] if level < _config.steps.size() else null


## A primeira forja escolhe o caminho; as outras seguem nele.
func can_forge(chosen: WeaponPathData) -> bool:
	var step: ForgeStepData = next_step()
	if step == null or chosen not in _paths or path != null and chosen != path:
		return false
	return amount_of(step.material) >= step.amount and (not chosen.needs_souls or amount_of(step.soul) > 0)


func forge(chosen: WeaponPathData) -> void:
	if can_forge(chosen):
		path = chosen
		level += 1
		weapon_changed.emit()


func can_temper() -> bool:
	return path != null and not is_tempered and relics() >= _config.relics_to_temper


func temper() -> void:
	if can_temper():
		_spent_relics += _config.relics_to_temper
		is_tempered = true
		weapon_changed.emit()


## Para um caminho de almas, precisa ter uma de cada nível que a arma já tem.
func can_switch(chosen: WeaponPathData) -> bool:
	if path == null or chosen == path or chosen not in _paths or relics() < _config.relics_to_switch:
		return false
	return not chosen.needs_souls or path.needs_souls or _config.steps.slice(0, level).all(
		func(step: ForgeStepData) -> bool: return amount_of(step.soul) > 0
	)


## Mantém o nível e perde a têmpera. As almas presas na arma voltam para ele.
func switch_to(chosen: WeaponPathData) -> void:
	if can_switch(chosen):
		_spent_relics += _config.relics_to_switch
		path = chosen
		is_tempered = false
		weapon_changed.emit()


func save_to(saved: ProgressSnapshot) -> void:
	saved.weapon_path = path.id if path != null else &""
	saved.weapon_level = level
	saved.is_weapon_tempered = is_tempered
	saved.spent_relics = _spent_relics


## Um caminho que não existe mais volta para a arma de sempre, com o material de volta.
func restore(saved: ProgressSnapshot) -> void:
	var place: int = _paths.find_custom(func(known: WeaponPathData) -> bool: return known.id == saved.weapon_path)
	level = clampi(saved.weapon_level, 0, _config.steps.size()) if place >= 0 else 0
	path = _paths[place] if level > 0 else null
	is_tempered = saved.is_weapon_tempered and path != null
	_spent_relics = saved.spent_relics


func _earned(material: MaterialData) -> int:
	return material.sources.filter(func(id: StringName) -> bool: return id in _cleared).size()


# O que está na arma conta como gasto, então basta olhar o nível dela.
func _used(material: MaterialData) -> int:
	var used: int = 0
	for step: ForgeStepData in _config.steps.slice(0, level):
		if step.material == material:
			used += step.amount
		if step.soul == material and path.needs_souls:
			used += 1
	return used
