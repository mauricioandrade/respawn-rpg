class_name BattleHero
extends Combatant
## Estado do herói durante a batalha.

## Como sai a próxima flecha.
enum Aim { CROOKED, STRAIGHT, STRONG }

var data: HeroBattleData
var magic: int
var gauge: int = 0
var is_defending: bool = false
## Parte do dano de que ele escapa escondido neste turno.
var evasion: float = 0.0
## Parte a mais de dano que ele recebe neste turno.
var exposure: float = 0.0
## Pontos da barra que a defesa deste turno já adiantou.
var prepaid_gauge: int = 0
var loses_next_turn: bool = false
## Passou este turno sem agir. Por isso, não perde o seguinte.
var lost_this_turn: bool = false
## Habilidades que ele já usou neste turno.
var used_this_turn: Array[StringName] = []
## Espíritos em campo, do mais antigo para o mais novo.
var summons: Array[ActiveSummon] = []

## Flechas certas garantidas que ainda tem.
var steady_shots: int = 0
## Força da próxima flecha.
var shot_multiplier: float = 1.0

## Doses de cada tinta, na ordem de LabData.
var inks: Array[int] = []
var drinks: Array[ActiveDrink] = []
## Vazio para quem não luta com cartas.
var hand: CardHand
## Males que os inimigos deixaram nele.
var ailments: Array[ActiveAilment] = []
## null: sem barreira.
var barrier: ActiveBarrier
## Nunca é null: sem lembrança, é uma que não muda nada.
var keepsake: KeepsakeData
## Nunca é null: sem marmita, é uma que não muda nada.
var meal: MealData
## Nunca é null: sem forja, é uma que não muda nada.
var weapon: WeaponData
## Peças que valem nesta luta.
var gear: Array[GearData] = []
## A lembrança ainda deve a ele uma magia de graça.
var has_free_magic: bool = false
## Ações que ele deixa de ter no próximo turno.
var actions_owed: int = 0
## Quem deixou a próxima habilidade de graça. null: ele paga normalmente.
var credit: SkillData
## Quem deixou a próxima carta mais forte. null: ela sai com a força de sempre.
var charge: SkillData
## Quem deixou o próximo golpe sem gastar as marcas. null: ele gasta normalmente.
var mark_saver: SkillData
## As de uma vez por luta que ele já usou.
var spent_skills: Array[StringName] = []

## O golpe que ele acabou de dar e quanto tirou. As que não gastam ação não contam.
var last_skill: SkillData
var last_skill_damage: float = 0.0
## A última habilidade que ele usou, fora o ataque básico.
var last_taught_skill: SkillData
## null: nenhuma está trancada.
var locked_skill: SkillData
var locked_turns_left: int = 0

## Nós da árvore que esperam o próximo golpe para deixá-lo mais forte.
var boosts: Array[TreeNodeData] = []
## O último golpe que gastou tinta.
var last_inked: StringName
## Já se reergueu nesta luta.
var had_second_wind: bool = false
## A árvore já devolveu magia por um inimigo que perdeu a vez.
var had_skip_magic: bool = false

# As da árvore que já saíram sem gastar ação.
var _spent_free_skills: Array[StringName] = []
var _basic_attacks: int = 0
var _next_is_straight: bool = false
var _crooked_in_a_row: int = 0


func _init(hero_data: HeroBattleData, life_multiplier: float = 1.0) -> void:
	super(hero_data.life * life_multiplier)
	data = hero_data
	magic = hero_data.magic
	keepsake = hero_data.keepsake if hero_data.keepsake != null else KeepsakeData.new()
	meal = hero_data.meal if hero_data.meal != null else MealData.new()
	weapon = hero_data.weapon if hero_data.weapon != null else WeaponData.new()
	gear = hero_data.gear.duplicate()
	has_free_magic = keepsake.frees_first_magic
	if hero_data.lab != null:
		inks.resize(hero_data.lab.ink_names.size())
		inks.fill(hero_data.lab.maximum)


## Entra na luta com o que sobrou da anterior.
func enter_with(current_life: float, current_magic: int) -> void:
	life = clampf(current_life, 1.0, max_life)
	magic = clampi(current_magic, 0, data.magic)


func gauge_ratio() -> float:
	return float(gauge) / data.gauge.maximum if data.gauge != null else 0.0


func can_pay(skill: SkillData) -> bool:
	for i: int in skill.ink_cost.size():
		if i >= inks.size() or inks[i] < skill.ink_cost[i]:
			return false
	return magic >= magic_cost(skill) and gauge >= gauge_cost(skill)


func magic_cost(skill: SkillData) -> int:
	if credit != null or uses_free_magic(skill):
		return 0
	return maxi(skill.magic_cost, magic) if skill.empties_magic else skill.magic_cost


## Esta habilidade gastaria a magia de graça da lembrança? O crédito dele sai antes.
func uses_free_magic(skill: SkillData) -> bool:
	return has_free_magic and credit == null and skill.magic_cost > 0 and not skill.empties_magic


## Usar agora não gasta ação?
func is_free(skill: SkillData) -> bool:
	return skill.is_free or skill.id not in _spent_free_skills and data.tree_nodes.any(
		func(node: TreeNodeData) -> bool: return node.free_first_skill != null and node.free_first_skill.id == skill.id
	)


func spend_free_use(skill: SkillData) -> void:
	if skill.id not in _spent_free_skills:
		_spent_free_skills.append(skill.id)


## Esta habilidade deixa no alvo, uma vez, o estado que consumiria?
func spares_status(skill: SkillData) -> bool:
	return data.tree_nodes.any(
		func(node: TreeNodeData) -> bool: return node.sparing_skill != null and node.sparing_skill.id == skill.id
	)


## O que os nós da árvore adiantam quando ele defende com a barra vazia.
func gauge_in_advance() -> int:
	if gauge > 0:
		return 0
	return data.tree_nodes.reduce(func(total: int, node: TreeNodeData) -> int: return total + node.gauge_when_defending, 0)


func keeps_cool() -> bool:
	return data.tree_nodes.any(func(node: TreeNodeData) -> bool: return node.full_gauge_costs_action)


## Força de quem vem cobrar a barra cheia contra o inimigo. 0: só cobram dele.
func charge_power() -> float:
	return data.tree_nodes.reduce(func(total: float, node: TreeNodeData) -> float: return total + node.charge_power, 0.0)


## Quanto o estado já gasto por um golpe ainda multiplica o segundo. 0: não vale para mais nenhum.
func second_consumed_multiplier() -> float:
	return data.tree_nodes.reduce(func(most: float, node: TreeNodeData) -> float: return maxf(most, node.second_consumed_multiplier), 0.0)


## Quanto do golpe sai de um inimigo com estas marcas.
func weight_of_marks(marks: int) -> float:
	return data.tree_nodes.reduce(
		func(total: float, node: TreeNodeData) -> float:
			return total * (node.heavy_marks_hit if node.heavy_marks > 0 and marks >= node.heavy_marks else 1.0),
		1.0
	)


func sheds_oldest_dose() -> bool:
	return data.tree_nodes.any(func(node: TreeNodeData) -> bool: return node.sheds_oldest_dose)


## Registra o golpe que gasta tinta e devolve quanto ele ganha por ser diferente do anterior.
func mix_ink(skill: SkillData) -> float:
	var is_mixed: bool = last_inked != &"" and last_inked != skill.id
	last_inked = skill.id
	if not is_mixed:
		return 1.0
	return data.tree_nodes.reduce(func(total: float, node: TreeNodeData) -> float: return total * node.mixed_ink_multiplier, 1.0)


## Deixa pronto o que espera por isto. Devolve os nós que ainda não estavam.
func ready_boosts(cause: TreeNodeData.BoostAfter) -> Array[TreeNodeData]:
	var added: Array[TreeNodeData] = data.tree_nodes.filter(
		func(node: TreeNodeData) -> bool: return node.boost_after == cause and node not in boosts
	)
	boosts.append_array(added)
	return added


## Tira e devolve os que valem para este golpe. A vantagem da flecha torta é só da flecha certa.
func take_boosts(is_straight_shot: bool) -> Array[TreeNodeData]:
	var taken: Array[TreeNodeData] = boosts.filter(
		func(node: TreeNodeData) -> bool: return is_straight_shot or node.boost_after != TreeNodeData.BoostAfter.CROOKED
	)
	boosts = boosts.filter(func(node: TreeNodeData) -> bool: return node not in taken)
	return taken


## O nó que o reergue agora, ou null. Vale uma vez por luta.
func second_wind() -> TreeNodeData:
	if had_second_wind or not is_alive():
		return null
	for node: TreeNodeData in data.tree_nodes:
		if life < max_life * node.second_wind_life:
			had_second_wind = true
			return node
	return null


## Magia que volta porque um inimigo perdeu a vez. Só a primeira vez na luta rende.
func skip_magic() -> int:
	if had_skip_magic:
		return 0
	had_skip_magic = true
	return data.tree_nodes.reduce(func(total: int, node: TreeNodeData) -> int: return total + node.magic_on_first_skip, 0)


func gauge_cost(skill: SkillData) -> int:
	return 0 if spares_gauge() else skill.gauge_cost


func spares_gauge() -> bool:
	return drinks.any(func(active: ActiveDrink) -> bool: return active.data.spares_gauge)


## A barra cheia não tira o turno dele?
func keeps_turn() -> bool:
	return drinks.any(func(active: ActiveDrink) -> bool: return active.data.keeps_turn)


## Doses que pesam na toxicidade.
func doses() -> int:
	return drinks.filter(func(active: ActiveDrink) -> bool: return not active.is_extra).size()


## Quantas doses o corpo aguenta. Só para quem mistura tintas.
func dose_limit() -> int:
	return data.lab.dose_limit - weapon.dose_limit_cut


## Conta um ataque básico e devolve as doses que ele repõe além das da habilidade.
func bonus_ink() -> int:
	_basic_attacks += 1
	return 1 if weapon.bonus_ink_every > 0 and _basic_attacks % weapon.bonus_ink_every == 0 else 0


## Está tão bem escondido que nenhum golpe pega?
func dodges_everything() -> bool:
	return evasion >= 1.0


## Com o que ele bebeu.
func attack() -> float:
	var value: float = data.attack
	for active: ActiveDrink in drinks:
		value *= active.data.attack_multiplier
	return value


## Quanto o dano dos golpes dele aumenta.
func hit_multiplier() -> float:
	var value: float = 1.0
	for active: ActiveDrink in drinks:
		value *= active.data.hit_multiplier
	return value


func defense() -> float:
	var value: float = data.defense
	for active: ActiveDrink in drinks:
		value *= active.data.defense_multiplier
	return value


## Quanto da vida máxima vem do que ele leva ou comeu.
func life_multiplier() -> float:
	return keepsake.life_multiplier * meal.life_multiplier


## Quanto do fogo do chão ainda machuca.
func fire_multiplier() -> float:
	return gear.reduce(func(total: float, piece: GearData) -> float: return total * piece.fire_multiplier, 1.0)


## A peça que o levantaria se ele caísse agora, ou null.
func reviver() -> GearData:
	for piece: GearData in gear:
		if piece.revive_ratio > 0.0:
			return piece
	return null


## Quanto a lembrança, a marmita e a arma aumentam qualquer golpe do lado dele, espíritos também.
func bonus_multiplier(enemy: BattleEnemy) -> float:
	var value: float = weapon.hit_multiplier * meal.hit_multiplier * keepsake.hit_multiplier * (1.0 + keepsake.missing_life_bonus * missing_life_ratio())
	return value * (keepsake.wounded_multiplier if enemy.life <= enemy.max_life * keepsake.wounded_below else 1.0)


## A habilidade que ele leva: a própria, ou a que abre este jeito de usar. null: é o ataque básico.
func taught_skill(skill: SkillData) -> SkillData:
	for known: SkillData in data.skills:
		if skill == known or skill in known.variants:
			return known
	return null


## Uma por vez: a nova solta a anterior.
func lock(skill: SkillData, turns: int) -> void:
	locked_skill = skill
	locked_turns_left = turns


## Devolve a habilidade que estava trancada, ou null.
func unlock() -> SkillData:
	var freed: SkillData = locked_skill
	locked_skill = null
	locked_turns_left = 0
	return freed


## Fim do turno. Devolve a habilidade que acabou de soltar, ou null.
func age_lock() -> SkillData:
	if locked_skill == null:
		return null
	locked_turns_left -= 1
	return unlock() if locked_turns_left <= 0 else null


## A tinta de que ele mais tem. Empate: a primeira.
func fullest_ink() -> int:
	return inks.find(inks.max())


## A tinta que mais falta. Empate: a primeira.
func scarcest_ink() -> int:
	return inks.find(inks.min())


## Fora do laboratório o efeito não soma: o repetido só recomeça a contar. Devolve true se ele é novo.
func renew_drink(drink: DrinkData) -> bool:
	for active: ActiveDrink in drinks:
		if active.data.status == drink.status:
			active.turns_left = drink.turns
			return false
	drinks.append(ActiveDrink.new(drink))
	return true


## Fim do turno: tira e devolve as doses que acabaram.
func age_drinks() -> Array[ActiveDrink]:
	var ended: Array[ActiveDrink] = []
	for active: ActiveDrink in drinks:
		active.turns_left -= 1
		if active.turns_left <= 0:
			ended.append(active)
	drinks = drinks.filter(func(active: ActiveDrink) -> bool: return active not in ended)
	return ended


func has_room_for(new_summon: SummonData) -> bool:
	return new_summon == null or summons.size() < new_summon.limit


## Parte do dano que passa pelos espíritos em campo.
func summon_protection() -> float:
	var absorbed: float = 0.0
	for summon: ActiveSummon in summons:
		absorbed += summon.data.absorption
	return 1.0 - absorbed


## Quanto do dano passa pela proteção dele. Elas não somam: vale a que proteger mais.
func shelter(defend_multiplier: float) -> float:
	var passes: float = own_shelter(defend_multiplier)
	return minf(passes, barrier.data.damage_multiplier) if barrier != null else passes


## O mesmo, sem contar a barreira: só a defesa e o esconderijo.
func own_shelter(defend_multiplier: float) -> float:
	for node: TreeNodeData in data.tree_nodes:
		defend_multiplier -= node.defend_cut
	return minf(defend_multiplier * keepsake.defend_multiplier if is_defending else 1.0, 1.0 - evasion)


## Fim do turno: tira e devolve a barreira se ela acabou agora.
func age_barrier() -> ActiveBarrier:
	if barrier == null:
		return null
	barrier.turns_left -= 1
	if barrier.turns_left > 0:
		return null
	var ended: ActiveBarrier = barrier
	barrier = null
	return ended


func aim() -> Aim:
	if steady_shots <= 0 and not _next_is_straight:
		return Aim.CROOKED
	var is_boosted: bool = boosts.any(func(node: TreeNodeData) -> bool: return node.boost_after == TreeNodeData.BoostAfter.CROOKED)
	return Aim.STRONG if shot_multiplier > 1.0 or is_boosted else Aim.STRAIGHT


## Sorteia a próxima flecha antes de o jogador escolher, para ele ver como ela sai.
func roll_aim(rng: RandomNumberGenerator) -> void:
	_next_is_straight = (
		_crooked_in_a_row >= data.aim.longest_crooked - weapon.crooked_cut or rng.randf() < data.aim.straight_chance
	)
	_crooked_in_a_row = 0 if _next_is_straight else _crooked_in_a_row + 1


## Gasta a flecha que estava na mira. As garantidas saem antes da sorteada.
func spend_shot(rng: RandomNumberGenerator) -> void:
	shot_multiplier = 1.0
	if steady_shots > 0:
		steady_shots -= 1
	if steady_shots == 0:
		roll_aim(rng)


func steady(skill: SkillData) -> void:
	steady_shots = maxi(steady_shots, skill.steady_shots)
	shot_multiplier = maxf(shot_multiplier, skill.next_shot_multiplier)


## Quanto do golpe dele sai com os males que carrega.
func strength_of(skill: SkillData) -> float:
	var value: float = 1.0
	for active: ActiveAilment in ailments:
		value *= active.data.basic_multiplier if skill == data.basic_attack else active.data.skill_multiplier
	return value


## Quanto os golpes doem a mais por causa dos males, da lembrança, da marmita e da arma, ou a menos pela árvore.
func taken_multiplier() -> float:
	var value: float = keepsake.taken_multiplier * meal.taken_multiplier * weapon.taken_multiplier
	for active: ActiveAilment in ailments:
		value *= active.data.taken_multiplier
	for node: TreeNodeData in data.tree_nodes:
		if gauge < node.low_gauge:
			value *= node.low_gauge_taken
	return value


func actions_lost() -> int:
	var lost: int = 0
	for active: ActiveAilment in ailments:
		lost += active.data.actions_lost
	return lost


## O mal que tira o turno dele. null: ele pode agir.
func stun() -> AilmentData:
	for active: ActiveAilment in ailments:
		if active.data.skips_turn:
			return active.data
	return null


## Depois de um golpe que tirou vida: tira e devolve os males que só valiam até ele.
func take_hit_ailments() -> Array[ActiveAilment]:
	var ended: Array[ActiveAilment] = ailments.filter(func(active: ActiveAilment) -> bool: return active.data.ends_on_hit)
	ailments = ailments.filter(func(active: ActiveAilment) -> bool: return not active.data.ends_on_hit)
	return ended


## Devolve true se o mal é novo. O que ele já tem só recomeça a contar.
func add_ailment(ailment: AilmentData) -> bool:
	var turns: int = maxi(1, ailment.turns - keepsake.ailment_turns_cut)
	for active: ActiveAilment in ailments:
		if active.data.status == ailment.status:
			active.turns_left = turns
			return false
	var added := ActiveAilment.new(ailment)
	added.turns_left = turns
	ailments.append(added)
	return true


## Fim do turno: tira e devolve os que acabaram.
func age_ailments() -> Array[ActiveAilment]:
	for active: ActiveAilment in ailments:
		active.turns_left -= 1
	var ended: Array[ActiveAilment] = ailments.filter(func(active: ActiveAilment) -> bool: return active.turns_left <= 0)
	ailments = ailments.filter(func(active: ActiveAilment) -> bool: return active.turns_left > 0)
	return ended
