class_name HeroProgress
extends RefCounted
## O que o herói carrega pela campanha: nível, vida, magia, bolsa, habilidades e o que já resolveu.

var level: int = 1
## Experiência acumulada dentro do nível atual.
var experience: int = 0
var life: float
var magic: int
var coins: int
## Quantas vezes já abriu uma loja, para o vendedor não se repetir.
var shop_visits: int = 0
## Sala do último acampamento em que esteve. Vazio: ainda não achou nenhum.
var camp: StringName
var items: Dictionary[ItemData, int]
## Atributos no nível atual, com as habilidades que ele está levando.
var stats: HeroBattleData
## A lembrança que ele leva. null: nenhuma. Muda só por carry.
var keepsake: KeepsakeData

var _base: HeroBattleData
var _config: CampaignConfig
var _learned: Array[SkillData] = []
var _equipped: Array[SkillData] = []
var _cleared: Array[StringName] = []


func _init(base: HeroBattleData, config: CampaignConfig) -> void:
	_base = base
	_config = config
	coins = config.starting_coins
	items = config.starting_items.duplicate()
	_equipped = base.skills.slice(0, config.equipped_limit)
	_refresh_stats()
	recover(1.0)


## Encontros vencidos, baús abertos e cenas já vistas: nada disso se repete.
func clear(id: StringName) -> void:
	if id != &"" and id not in _cleared:
		_cleared.append(id)


func is_cleared(id: StringName) -> bool:
	return id in _cleared


## Aprende uma das habilidades que a ficha guarda para mais tarde. Se couber, já leva para a luta.
func learn(skill: SkillData) -> void:
	if skill in _learnable() and skill not in _learned:
		_learned.append(skill)
		if not is_build_full():
			_equipped.append(skill)
		_refresh_stats()


## Tudo o que ele sabe, levando ou não.
func known_skills() -> Array[SkillData]:
	return _base.skills + _learned


func is_equipped(skill: SkillData) -> bool:
	return skill in _equipped


func is_build_full() -> bool:
	return _equipped.size() >= _config.equipped_limit


## A última não sai: sem nenhuma, o menu de habilidades ficaria vazio.
func can_toggle(skill: SkillData) -> bool:
	return _equipped.size() > 1 if is_equipped(skill) else skill in known_skills() and not is_build_full()


## Põe ou tira uma habilidade das que ele leva para a luta.
func toggle(skill: SkillData) -> void:
	if not can_toggle(skill):
		return
	if is_equipped(skill):
		_equipped.erase(skill)
	else:
		_equipped.append(skill)
	_refresh_stats()


## Receitas que ainda não viraram habilidade.
func open_fusions() -> Array[FusionData]:
	return _base.fusions.filter(func(fusion: FusionData) -> bool: return fusion.result not in _learned)


func can_fuse(fusion: FusionData) -> bool:
	return fusion in open_fusions() and fusion.first in known_skills() and fusion.second in known_skills()


func fuse(fusion: FusionData) -> void:
	if can_fuse(fusion):
		learn(fusion.result)


## Leva esta lembrança no lugar da que tinha. null: não leva nenhuma. A vida a mais só enche com descanso.
func carry(chosen: KeepsakeData) -> void:
	keepsake = chosen
	_refresh_stats()
	life = minf(life, stats.life)


func is_full(item: ItemData) -> bool:
	return items.get(item, 0) >= item.max_carried


func can_buy(item: ItemData) -> bool:
	return coins >= item.price and not is_full(item)


func buy(item: ItemData) -> void:
	if can_buy(item):
		coins -= item.price
		items[item] = items.get(item, 0) + 1


## Garante pelo menos esta parte da vida e da magia. Nunca tira nada.
func recover(ratio: float) -> void:
	life = maxf(life, stats.life * ratio)
	magic = maxi(magic, roundi(stats.magic * ratio))


func experience_to_next() -> int:
	return _config.experience_needed[level - 1] if level < _config.max_level() else 0


## Leva para o mapa o estado com que o herói saiu da luta.
func keep_from(battle: Battle) -> void:
	life = clampf(battle.hero.life, 1.0, stats.life)
	magic = battle.hero.magic
	items = battle.items.duplicate()


## Perdeu a luta: o que levaram do bolso não volta.
func lose(battle: Battle) -> void:
	coins = maxi(0, coins - battle.stolen_coins)


## Guarda o estado da luta vencida e soma a recompensa. Subir de nível cura tudo.
func win(battle: Battle) -> BattleReward:
	keep_from(battle)
	var reward := BattleReward.new()
	for enemy: BattleEnemy in battle.enemies:
		reward.coins += enemy.data.coins
		if level < _config.max_level():
			reward.experience += _config.experience_from(enemy.data, level)
	coins += reward.coins
	life = minf(stats.life, life + stats.life * _config.victory_life_ratio)
	magic = mini(stats.magic, magic + roundi(stats.magic * _config.victory_magic_ratio))
	if _gain_experience(reward.experience):
		reward.new_level = level
	return reward


func snapshot() -> ProgressSnapshot:
	var saved := ProgressSnapshot.new()
	saved.level = level
	saved.experience = experience
	saved.life = life
	saved.magic = magic
	saved.coins = coins
	saved.camp = camp
	saved.shop_visits = shop_visits
	for item: ItemData in items:
		saved.items[item.id] = items[item]
	for skill: SkillData in _learned:
		saved.skills.append(skill.id)
	for skill: SkillData in _equipped:
		saved.equipped.append(skill.id)
	saved.keepsake = keepsake.id if keepsake != null else &""
	saved.cleared = _cleared.duplicate()
	return saved


## Volta ao estado salvo. Itens e habilidades que não existem mais são ignorados.
func restore(saved: ProgressSnapshot) -> void:
	level = clampi(saved.level, 1, _config.max_level())
	experience = clampi(saved.experience, 0, maxi(0, experience_to_next() - 1))
	coins = saved.coins
	camp = saved.camp
	shop_visits = saved.shop_visits
	items.clear()
	for id: StringName in saved.items:
		var item: ItemData = _config.item_by_id(id)
		if item != null:
			items[item] = mini(saved.items[id], item.max_carried)
	_learned = _learnable().filter(func(skill: SkillData) -> bool: return skill.id in saved.skills)
	_equipped = known_skills().filter(func(skill: SkillData) -> bool: return skill.id in saved.equipped)
	# Save de antes das builds: leva as primeiras que couberem.
	if _equipped.is_empty():
		_equipped = known_skills()
	_equipped = _equipped.slice(0, _config.equipped_limit)
	_cleared = saved.cleared.duplicate()
	keepsake = _config.keepsake_by_id(saved.keepsake)
	_refresh_stats()
	life = clampf(saved.life, 1.0, stats.life)
	magic = clampi(saved.magic, 0, stats.magic)


func _gain_experience(amount: int) -> bool:
	var before: int = level
	experience += amount
	while level < _config.max_level() and experience >= experience_to_next():
		experience -= experience_to_next()
		level += 1
	if level == _config.max_level():
		experience = 0
	if level == before:
		return false
	_refresh_stats()
	recover(1.0)
	return true


func _learnable() -> Array[SkillData]:
	var skills: Array[SkillData] = _base.later_skills.duplicate()
	for fusion: FusionData in _base.fusions:
		skills.append(fusion.result)
	return skills


func _refresh_stats() -> void:
	var ratio: float = _config.stat_ratio(level)
	stats = _base.duplicate()
	stats.keepsake = keepsake
	stats.life = roundf(_base.life * ratio * (keepsake.life_multiplier if keepsake != null else 1.0))
	stats.magic = roundi(_base.magic * ratio)
	stats.attack = roundf(_base.attack * ratio)
	stats.defense = roundf(_base.defense * ratio)
	# Sempre na ordem em que aprendeu, para o menu da batalha não mudar de lugar.
	stats.skills = known_skills().filter(is_equipped)
