class_name SwappedRecordData
extends Resource
## Uma das Fichas Trocadas: o general de um herói contra todos os outros. Um .tres por general em data/challenges/fichas/.

## Marca no progresso a vitória sobre este general.
@export var id: StringName
## O herói de quem este general é. Contra ele, a luta é a da campanha.
@export var owner: StringName
@export var enemy: EnemyData
@export var speaker: SpeakerData
## O que o general diz antes da primeira luta. Chave: id do herói.
@export var taunts: Dictionary[StringName, String] = {}
@export var replies: Dictionary[StringName, String] = {}
## Vida do general contra cada herói, medida com o dano dele.
@export var lives: Dictionary[StringName, float] = {}
## O que ele grita na segunda etapa, quando a fala da campanha só serve para o dono. Vazio: a mesma.
@export var half_life_line: String


func has_match(hero_id: StringName) -> bool:
	return hero_id in lives


func talk_mark() -> StringName:
	return StringName("%s_conversa" % id)


func talk_for(hero_id: StringName) -> DialogueData:
	var taunt := DialogueLine.new()
	taunt.speaker = speaker
	taunt.text = taunts[hero_id]
	var reply := DialogueLine.new()
	reply.text = replies[hero_id]
	var talk := DialogueData.new()
	talk.lines = [taunt, reply]
	return talk


## O general com a vida acertada para este herói. Os golpes são os da campanha.
func enemy_for(hero_id: StringName) -> EnemyData:
	var foe: EnemyData = enemy.duplicate()
	foe.life = lives[hero_id]
	var phases: Array[EnemyPhaseData] = []
	for phase: EnemyPhaseData in enemy.phases:
		phases.append(phase.duplicate())
	# A conversa da mesa já apresentou a luta.
	phases[0].announcement = ""
	if half_life_line != "":
		phases[1].announcement = half_life_line
	foe.phases = phases
	return foe
