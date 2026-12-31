class_name SkillText
extends RefCounted
## Texto que explica uma habilidade, igual na batalha e na fogueira.

const FLOOR_TEXTS: Dictionary[FloorData.Effect, String] = {
	FloorData.Effect.SPILL: "\nDerrama óleo.",
	FloorData.Effect.LIGHT: "\nAcende óleo.",
	FloorData.Effect.DOUSE: "\nApaga fogo.",
}


const UNKNOWN: String = "???"


## O que ele ainda não sabe aparece como ???.
static func recipe(fusion: FusionData, known: Array[SkillData]) -> String:
	return "%s + %s" % [
		fusion.first.display_name if fusion.first in known else UNKNOWN,
		fusion.second.display_name if fusion.second in known else UNKNOWN,
	]


static func describe(skill: SkillData, hero: HeroBattleData) -> String:
	var text: String = skill.description + FLOOR_TEXTS.get(skill.floor_effect, "")
	if skill.empties_magic:
		text += "\nZera a magia."
	elif skill.magic_cost > 0:
		text += "\nCusta %d de magia." % skill.magic_cost
	if skill.gauge_cost > 0 and skill.empties_gauge:
		text += "\nZera %s." % hero.gauge.display_name
	elif skill.gauge_cost > 0:
		text += "\nCusta %d de %s." % [skill.gauge_cost, hero.gauge.display_name]
	var ink_cost: Array[int] = skill.ink_cost
	# Quando cada jeito gasta uma tinta, só dá para dizer na hora de escolher.
	if not skill.variants.is_empty() and skill.variants.all(
		func(way: SkillData) -> bool: return way.ink_cost == skill.variants[0].ink_cost
	):
		ink_cost = skill.variants[0].ink_cost
	var inks: Array[String] = []
	for i: int in ink_cost.size():
		if ink_cost[i] > 0:
			inks.append("%d %s" % [ink_cost[i], hero.lab.ink_names[i]])
	if not inks.is_empty():
		text += "\nGasta %s." % " e ".join(inks) if inks.size() < 3 else "\nGasta %d de cada tinta." % ink_cost.max()
	if skill.is_once_per_battle:
		text += "\n1 vez por luta."
	return text
