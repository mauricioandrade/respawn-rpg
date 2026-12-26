class_name ProgressSnapshot
extends RefCounted
## Progresso como vai para o save: só números e ids.

var level: int = 1
var experience: int = 0
var life: float = 0.0
var magic: int = 0
var coins: int = 0
var camp: StringName
var items: Dictionary[StringName, int] = {}
var skills: Array[StringName] = []
## Vazio nos saves de antes das builds.
var equipped: Array[StringName] = []
var cleared: Array[StringName] = []


func to_dictionary() -> Dictionary:
	return {
		"level": level,
		"experience": experience,
		"life": life,
		"magic": magic,
		"coins": coins,
		"camp": String(camp),
		"items": items,
		"skills": skills,
		"equipped": equipped,
		"cleared": cleared,
	}


## Devolve null se faltar algum campo ou se o valor não fizer sentido.
static func from_dictionary(source: Dictionary) -> ProgressSnapshot:
	for key: String in ["level", "experience", "life", "magic", "coins"]:
		if not _is_amount(source.get(key)):
			return null
	if source["level"] < 1.0 or not source.get("items") is Dictionary:
		return null
	for key: String in ["skills", "cleared"]:
		if not _is_id_list(source.get(key)):
			return null
	if not _is_id_list(source.get("equipped", [])):
		return null
	# Os primeiros saves da versão 2 ainda não tinham acampamento.
	var saved_camp: Variant = source.get("camp", "")
	if not saved_camp is String or (saved_camp != "" and not (saved_camp as String).is_valid_ascii_identifier()):
		return null
	var snapshot := ProgressSnapshot.new()
	snapshot.camp = StringName(saved_camp)
	snapshot.level = int(source["level"])
	snapshot.experience = int(source["experience"])
	snapshot.life = source["life"]
	snapshot.magic = int(source["magic"])
	snapshot.coins = int(source["coins"])
	for id: String in source["items"]:
		if not _is_amount(source["items"][id]):
			return null
		snapshot.items[StringName(id)] = int(source["items"][id])
	for id: String in source["skills"]:
		snapshot.skills.append(StringName(id))
	for id: String in source.get("equipped", []):
		snapshot.equipped.append(StringName(id))
	for id: String in source["cleared"]:
		snapshot.cleared.append(StringName(id))
	return snapshot


# O JSON só tem números com casas decimais.
static func _is_amount(value: Variant) -> bool:
	return value is float and is_finite(value) and value >= 0.0


static func _is_id_list(value: Variant) -> bool:
	return value is Array and (value as Array).all(func(id: Variant) -> bool: return id is String)
