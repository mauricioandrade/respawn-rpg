class_name SkillText
extends RefCounted
## Texto que explica uma habilidade, igual na batalha e na fogueira.


static func describe(skill: SkillData, gauge: GaugeData) -> String:
	var text: String = skill.description
	if skill.magic_cost > 0:
		text += "\nCusta %d de magia." % skill.magic_cost
	if skill.gauge_cost > 0 and skill.empties_gauge:
		text += "\nGasta o %s." % gauge.display_name
	elif skill.gauge_cost > 0:
		text += "\nCusta %d de %s." % [skill.gauge_cost, gauge.display_name]
	return text
