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
## A marmita que ainda vale, e por quantas lutas. null: nenhuma.
var meal: MealData
var meal_fights: int = 0
var forge: WeaponForge
var tree: SkillTree

var _base: HeroBattleData
var _config: CampaignConfig
var _learned: Array[SkillData] = []
var _equipped: Array[SkillData] = []
var _cleared: Array[StringName] = []
var _gear: Array[GearData] = []
# As que já acabaram: não valem mais, e não voltam para a loja.
var _spent_gear: Array[GearData] = []
var _stitches: Dictionary[StringName, int] = {}


func _init(base: HeroBattleData, config: CampaignConfig) -> void:
	_base = base
	_config = config
	coins = config.starting_coins
	items = config.starting_items.duplicate()
	_equipped = base.skills.slice(0, config.equipped_limit)
	forge = WeaponForge.new(base.weapon_paths, config.forge, _cleared)
	forge.weapon_changed.connect(_on_equipment_changed)
	tree = SkillTree.new(base.tree_branches, config.tree)
	tree.tree_changed.connect(_on_equipment_changed)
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
	return items.get(item, 0) >= item.max_carried or carried_items() >= bag_slots()


func carried_items() -> int:
	return items.values().reduce(func(total: int, amount: int) -> int: return total + amount, 0)


func bag_slots() -> int:
	return _gear.reduce(func(total: int, piece: GearData) -> int: return total + piece.bag_slots, _config.bag_slots)


func can_buy(item: ItemData) -> bool:
	return coins >= item.price and not is_full(item)


func buy(item: ItemData) -> void:
	if can_buy(item):
		coins -= item.price
		items[item] = items.get(item, 0) + 1


func can_eat(chosen: MealData) -> bool:
	return coins >= chosen.price and not (chosen == meal and meal_fights >= chosen.fights)


## Troca a marmita anterior. O que ela dá de vida e magia já vem cheio.
func eat(chosen: MealData) -> void:
	if not can_eat(chosen):
		return
	coins -= chosen.price
	var before: HeroBattleData = stats
	meal = chosen
	meal_fights = chosen.fights
	_refresh_stats()
	life = clampf(life + stats.life - before.life, 1.0, stats.life)
	magic = clampi(magic + stats.magic - before.magic, 0, stats.magic)


## Conta também a que já acabou.
func has_owned(piece: GearData) -> bool:
	return piece in _gear or piece in _spent_gear


func can_acquire(piece: GearData) -> bool:
	return coins >= piece.price and not has_owned(piece)


func acquire(piece: GearData) -> void:
	if can_acquire(piece):
		coins -= piece.price
		_gear.append(piece)
		_refresh_stats()


## Como a lembrança está hoje, com as costuras que já ganhou.
func worn(chosen: KeepsakeData) -> KeepsakeData:
	return chosen.after_stitches(stitches_on(chosen))


func stitches_on(chosen: KeepsakeData) -> int:
	return _stitches.get(chosen.id, 0)


## Cabe mais uma costura na que ele está levando?
func has_stitch_left() -> bool:
	return keepsake != null and stitches_on(keepsake) < mini(_config.stitch_prices.size(), keepsake.stitched.size())


## Só vale enquanto has_stitch_left.
func stitch_price() -> int:
	return _config.stitch_prices[stitches_on(keepsake)]


func can_stitch() -> bool:
	return has_stitch_left() and coins >= stitch_price()


func stitch() -> void:
	if can_stitch():
		coins -= stitch_price()
		_stitches[keepsake.id] = stitches_on(keepsake) + 1
		_refresh_stats()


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
	if battle.spent_gear != null:
		_gear.erase(battle.spent_gear)
		_spent_gear.append(battle.spent_gear)
	if meal != null:
		meal_fights -= 1
		if meal_fights <= 0:
			meal = null
	_refresh_stats()
	life = minf(life, stats.life)
	magic = mini(magic, stats.magic)


## O pouco de vida e magia que volta depois de vencer.
func catch_breath() -> void:
	life = minf(stats.life, life + stats.life * _config.victory_life_ratio)
	magic = mini(stats.magic, magic + roundi(stats.magic * _config.victory_magic_ratio))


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
	reward.coins = roundi(reward.coins * _coin_multiplier())
	coins += reward.coins
	catch_breath()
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
	saved.meal = meal.id if meal != null else &""
	saved.meal_fights = meal_fights if meal != null else 0
	saved.gear.assign(_gear.map(func(piece: GearData) -> StringName: return piece.id))
	saved.spent_gear.assign(_spent_gear.map(func(piece: GearData) -> StringName: return piece.id))
	saved.stitches = _stitches.duplicate()
	saved.cleared = _cleared.duplicate()
	forge.save_to(saved)
	tree.save_to(saved)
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
	# Sem trocar a lista: a forja lê a mesma.
	_cleared.assign(saved.cleared)
	forge.restore(saved)
	_update_tree()
	tree.restore(saved)
	keepsake = _config.keepsake_by_id(saved.keepsake)
	meal = _config.meal_by_id(saved.meal) if saved.meal_fights > 0 else null
	meal_fights = mini(saved.meal_fights, meal.fights) if meal != null else 0
	_gear = _config.gear.filter(func(piece: GearData) -> bool: return piece.id in saved.gear)
	_spent_gear = _config.gear.filter(func(piece: GearData) -> bool: return piece.id in saved.spent_gear)
	_stitches = saved.stitches.duplicate()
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


# A arma ou a árvore mudou.
func _on_equipment_changed() -> void:
	_refresh_stats()
	magic = mini(magic, stats.magic)


func _coin_multiplier() -> float:
	return _gear.reduce(func(total: float, piece: GearData) -> float: return total * piece.coin_multiplier, 1.0)


func _learnable() -> Array[SkillData]:
	var skills: Array[SkillData] = _base.later_skills.duplicate()
	for fusion: FusionData in _base.fusions:
		skills.append(fusion.result)
	return skills


func _update_tree() -> void:
	tree.follow(level, known_skills() + ([_base.basic_attack] as Array[SkillData]))


func _refresh_stats() -> void:
	_update_tree()
	var ratio: float = _config.stat_ratio(level)
	stats = _base.duplicate()
	var carried: KeepsakeData = worn(keepsake) if keepsake != null else null
	stats.keepsake = carried
	stats.meal = meal
	stats.gear = _gear.duplicate()
	stats.life = roundf(_base.life * ratio * (carried.life_multiplier if carried != null else 1.0) * (meal.life_multiplier if meal != null else 1.0))
	stats.magic = roundi(_base.magic * ratio * (meal.magic_multiplier if meal != null else 1.0))
	stats.weapon = forge.weapon()
	if stats.weapon != null:
		stats.magic = maxi(0, stats.magic + stats.weapon.magic_change)
	stats.magic += tree.magic_change()
	stats.attack = roundf(_base.attack * ratio)
	stats.defense = roundf(_base.defense * ratio)
	# Sempre na ordem em que aprendeu, para o menu da batalha não mudar de lugar.
	# Uma lista nova: a de stats ainda é a da ficha.
	var carried_skills: Array[SkillData] = []
	carried_skills.assign(known_skills().filter(is_equipped).map(tree.improved))
	stats.skills = carried_skills
	stats.basic_attack = tree.improved(_base.basic_attack)
	stats.tree_nodes = tree.lit_nodes()
	stats.card_skills = tree.improved_cards(_base.deck)
	tree.improve_sheet(stats)
