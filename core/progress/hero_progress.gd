class_name HeroProgress
extends RefCounted
## O que o herói carrega pela campanha: nível, vida, magia, bolsa, habilidades e o que já resolveu.

var level: int = 1
## Experiência acumulada dentro do nível atual.
var experience: int = 0
var life: float
var magic: int
var coins: int
## Sala do último acampamento em que esteve. Vazio: ainda não achou nenhum.
var camp: StringName
var items: Dictionary[ItemData, int]
## Atributos e habilidades do herói no nível atual.
var stats: HeroBattleData

var _base: HeroBattleData
var _config: CampaignConfig
var _learned: Array[SkillData] = []
var _cleared: Array[StringName] = []


func _init(base: HeroBattleData, config: CampaignConfig) -> void:
	_base = base
	_config = config
	coins = config.starting_coins
	items = config.starting_items.duplicate()
	_refresh_stats()
	recover(1.0)


## Encontros vencidos, baús abertos e cenas já vistas: nada disso se repete.
func clear(id: StringName) -> void:
	if id != &"" and id not in _cleared:
		_cleared.append(id)


func is_cleared(id: StringName) -> bool:
	return id in _cleared


## Aprende uma das habilidades que a ficha guarda para mais tarde.
func learn(skill: SkillData) -> void:
	if skill in _base.later_skills and skill not in _learned:
		_learned.append(skill)
		_refresh_stats()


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
	for item: ItemData in items:
		saved.items[item.id] = items[item]
	for skill: SkillData in _learned:
		saved.skills.append(skill.id)
	saved.cleared = _cleared.duplicate()
	return saved


## Volta ao estado salvo. Itens e habilidades que não existem mais são ignorados.
func restore(saved: ProgressSnapshot) -> void:
	level = clampi(saved.level, 1, _config.max_level())
	experience = clampi(saved.experience, 0, maxi(0, experience_to_next() - 1))
	coins = saved.coins
	camp = saved.camp
	items.clear()
	for id: StringName in saved.items:
		var item: ItemData = _config.item_by_id(id)
		if item != null:
			items[item] = mini(saved.items[id], item.max_carried)
	_learned = _base.later_skills.filter(func(skill: SkillData) -> bool: return skill.id in saved.skills)
	_cleared = saved.cleared.duplicate()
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


func _refresh_stats() -> void:
	var ratio: float = _config.stat_ratio(level)
	stats = _base.duplicate()
	stats.life = roundf(_base.life * ratio)
	stats.magic = roundi(_base.magic * ratio)
	stats.attack = roundf(_base.attack * ratio)
	stats.defense = roundf(_base.defense * ratio)
	stats.skills = _base.skills + _learned
