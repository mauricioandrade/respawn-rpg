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
## Vazia: não leva nenhuma, ou o save é de antes das lembranças.
var keepsake: StringName
var cleared: Array[StringName] = []
## Zero nos saves de antes das frases do Cogu.
var shop_visits: int = 0
## O que veio da loja. Tudo vazio nos saves de antes dela.
var meal: StringName
var meal_fights: int = 0
var gear: Array[StringName] = []
var spent_gear: Array[StringName] = []
## Costuras de cada lembrança, pelo id dela.
var stitches: Dictionary[StringName, int] = {}
## A forja. Tudo vazio nos saves de antes dela: o material sai das lutas já vencidas.
var weapon_path: StringName
var weapon_level: int = 0
var is_weapon_tempered: bool = false
var spent_relics: int = 0
## Nós acesos em cada ramo da árvore, pelo id dele. Vazio nos saves de antes dela.
var tree: Dictionary[StringName, int] = {}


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
		"keepsake": String(keepsake),
		"cleared": cleared,
		"shop_visits": shop_visits,
		"meal": String(meal),
		"meal_fights": meal_fights,
		"gear": gear,
		"spent_gear": spent_gear,
		"stitches": stitches,
		"weapon_path": String(weapon_path),
		"weapon_level": weapon_level,
		"is_weapon_tempered": is_weapon_tempered,
		"spent_relics": spent_relics,
		"tree": tree,
	}


## Devolve null se faltar algum campo ou se o valor não fizer sentido.
static func from_dictionary(source: Dictionary) -> ProgressSnapshot:
	for key: String in ["level", "experience", "life", "magic", "coins"]:
		if not _is_amount(source.get(key)):
			return null
	for key: String in ["shop_visits", "meal_fights", "weapon_level", "spent_relics"]:
		if not _is_amount(source.get(key, 0.0)):
			return null
	if not source.get("is_weapon_tempered", false) is bool:
		return null
	for key: String in ["stitches", "tree"]:
		if not source.get(key, {}) is Dictionary:
			return null
	if source["level"] < 1.0 or not source.get("items") is Dictionary:
		return null
	for key: String in ["skills", "cleared"]:
		if not _is_id_list(source.get(key)):
			return null
	for key: String in ["equipped", "gear", "spent_gear"]:
		if not _is_id_list(source.get(key, [])):
			return null
	# Os primeiros saves da versão 2 ainda não tinham acampamento nem lembrança.
	for key: String in ["camp", "keepsake", "meal", "weapon_path"]:
		var id: Variant = source.get(key, "")
		if not id is String or (id != "" and not (id as String).is_valid_ascii_identifier()):
			return null
	var snapshot := ProgressSnapshot.new()
	snapshot.camp = StringName(source.get("camp", ""))
	snapshot.keepsake = StringName(source.get("keepsake", ""))
	snapshot.level = int(source["level"])
	snapshot.experience = int(source["experience"])
	snapshot.life = source["life"]
	snapshot.magic = int(source["magic"])
	snapshot.coins = int(source["coins"])
	snapshot.shop_visits = int(source.get("shop_visits", 0.0))
	snapshot.meal = StringName(source.get("meal", ""))
	snapshot.meal_fights = int(source.get("meal_fights", 0.0))
	snapshot.weapon_path = StringName(source.get("weapon_path", ""))
	snapshot.weapon_level = int(source.get("weapon_level", 0.0))
	snapshot.is_weapon_tempered = source.get("is_weapon_tempered", false)
	snapshot.spent_relics = int(source.get("spent_relics", 0.0))
	for id: String in source.get("gear", []):
		snapshot.gear.append(StringName(id))
	for id: String in source.get("spent_gear", []):
		snapshot.spent_gear.append(StringName(id))
	var stitched: Dictionary = source.get("stitches", {})
	for id: String in stitched:
		if not _is_amount(stitched[id]):
			return null
		snapshot.stitches[StringName(id)] = int(stitched[id])
	var lit: Dictionary = source.get("tree", {})
	for id: String in lit:
		if not _is_amount(lit[id]):
			return null
		snapshot.tree[StringName(id)] = int(lit[id])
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
