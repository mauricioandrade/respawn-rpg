class_name Campfire
extends StaticBody3D
## Fogueira: descansa, troca as habilidades e a lembrança, melhora a árvore, e vira o lugar para onde o herói volta quando perde.

const REST_SOUND: AudioStream = preload("res://assets/sons/mundo/descanso.wav")
const FUSION_SOUND: AudioStream = preload("res://assets/sons/mundo/fusao.wav")

@export var point: ExaminePoint
@export var after: DialogueData
## O que o herói pensa no primeiro descanso aqui. Vazio: nada.
@export var thought: DialogueData
@export var thought_id: StringName

@onready var _menu: CampfireMenu = $CampfireMenu
@onready var _skills: SkillsUI = $SkillsUI
@onready var _keepsakes: KeepsakesUI = $KeepsakesUI
@onready var _tree: TreeUI = $TreeUI


func _ready() -> void:
	# Chegar já basta para voltar aqui; descansar é outra coisa.
	GameState.progress.camp = StringName(owner.scene_file_path.get_file().get_basename())
	point.used.connect(_on_used)


func _on_used() -> void:
	var room := owner as Room
	room.hero.stop()
	var choice: CampfireMenu.Choice = await _menu.open()
	while choice in [CampfireMenu.Choice.SKILLS, CampfireMenu.Choice.TREE, CampfireMenu.Choice.KEEPSAKES]:
		if choice == CampfireMenu.Choice.SKILLS:
			await _choose_skills(room)
		else:
			if choice == CampfireMenu.Choice.TREE:
				await _tree.open()
			else:
				await _keepsakes.open()
			GameState.save()
			room.refresh_status()
		choice = await _menu.open(choice)
	if choice == CampfireMenu.Choice.REST:
		AudioBus.play(REST_SOUND, 0.0, false)
		GameState.progress.recover(GameState.camp_heal_ratio())
		GameState.save()
		room.refresh_status()
		await room.talk(after)
		await _think(room)
	else:
		room.hero.resume()


func _think(room: Room) -> void:
	if thought == null or GameState.progress.is_cleared(thought_id):
		return
	await room.talk(thought)
	GameState.progress.clear(thought_id)
	GameState.save()


func _choose_skills(room: Room) -> void:
	var fusion: FusionData = await _skills.open()
	while fusion != null:
		AudioBus.play(FUSION_SOUND, 0.0, false)
		GameState.progress.fuse(fusion)
		GameState.save()
		await room.talk(fusion.lesson)
		room.hero.stop()
		fusion = await _skills.open(fusion.result)
	GameState.save()
