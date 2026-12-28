class_name BattleAction
extends RefCounted
## Escolha do jogador para uma ação do turno.

enum Kind { SKILL, ITEM, DEFEND, FLEE, LIGHT }

var kind: Kind
var skill: SkillData
var item: ItemData
var target: int
## Posição da carta na mão, ou CardHand.SLEEVE.
var card: int


func _init(action_kind: Kind, target_index: int = 0) -> void:
	kind = action_kind
	target = target_index


## Serve também para o ataque básico, que é uma habilidade sem custo.
static func use_skill(chosen: SkillData, target_index: int = 0, card_index: int = 0) -> BattleAction:
	var action := BattleAction.new(Kind.SKILL, target_index)
	action.skill = chosen
	action.card = card_index
	return action


static func use_item(chosen: ItemData, target_index: int = 0) -> BattleAction:
	var action := BattleAction.new(Kind.ITEM, target_index)
	action.item = chosen
	return action


static func defend() -> BattleAction:
	return BattleAction.new(Kind.DEFEND)


## Acende o óleo do chão. Qualquer herói pode.
static func light() -> BattleAction:
	return BattleAction.new(Kind.LIGHT)


static func flee() -> BattleAction:
	return BattleAction.new(Kind.FLEE)
