class_name BattleUI
extends PixelCanvas
## Interface da batalha: mensagem, avisos dos inimigos, barras, menu e o fim da luta.

signal continued

const NUMBER_RISE: float = 18.0
const INK := Color("0c0a16")
const OIL_TEXT: String = "Óleo no chão"
const FIRE_TEXT: String = "Fogo no chão: %d"
## Altura da caixa de aviso com uma linha só.
const MESSAGE_HEIGHT: float = 20.0
## O que cada linha a mais soma.
const LINE_STEP: float = 13.0
## O mais perto que uma placa chega da borda da tela.
const PLATE_SIDE: float = 4.0
## Ao lado do inimigo enorme, abaixo do aviso do chão.
const PLATE_BESIDE_TOP: float = 48.0
## Comprimento da barra ao lado do inimigo. Nome de golpe até aqui não empurra a placa.
const PLATE_ROOM: float = 150.0
## Duas placas com essa diferença de altura não se tocam.
const PLATE_HEIGHT: float = 32.0
## Do alto da placa até a cabeça do inimigo.
const PLATE_RISE: float = 34.0
## Espaço entre os nomes de duas placas vizinhas.
const PLATE_GAP: float = 4.0
## Linhas que o quadro de fim de luta mostra sem crescer.
const ENDING_LINES: int = 3
const ENDING_LINE_HEIGHT: float = 12.0

var _camera: Camera3D
var _plates: Array[EnemyPlate] = []
var _is_waiting: bool = false
var _balloon := SpeechBalloon.new()
var _ring: PressRing

@onready var menu: BattleMenu = $Screen/Menu
@onready var status: BattleStatus = $Screen/Status
@onready var _floor: Label = $Screen/Floor/Text
@onready var _floor_box: Control = $Screen/Floor
@onready var _screen: Control = $Screen
@onready var _message: Label = $Screen/MessageBox/Message
@onready var _message_box: Control = $Screen/MessageBox
@onready var _hero_name: Label = $Screen/HeroName
@onready var _description: Label = $Screen/Description
@onready var _icon_box: Control = $Screen/IconBox
@onready var _icon: TextureRect = $Screen/IconBox/Icon
@onready var _ending: Control = $Screen/Ending
@onready var _ending_title: Label = $Screen/Ending/Title
@onready var _ending_text: Label = $Screen/Ending/Text
@onready var _ending_hint: HintLabel = $Screen/Ending/Hint
@onready var _ending_height: float = _ending.size.y
@onready var _ending_hint_top: float = _ending_hint.position.y


func setup(hero_data: HeroData, battle: Battle, camera: Camera3D, config: CombatConfig) -> void:
	_camera = camera
	_hero_name.text = hero_data.display_name
	_screen.add_child(_balloon)
	# Atrás do quadro de fim de luta.
	_screen.move_child(_balloon, _ending.get_index())
	_ring = PressRing.new(config)
	_screen.add_child(_ring)
	_screen.move_child(_ring, _ending.get_index())
	status.setup(battle.hero, hero_data.accent)
	menu.setup(battle, config.ground)
	menu.description_changed.connect(func(text: String) -> void: _description.text = text)
	menu.icon_changed.connect(_show_icon)
	menu.target_pointed.connect(_point_at)
	for enemy: BattleEnemy in battle.enemies:
		var plate := EnemyPlate.new()
		_screen.add_child(plate)
		_screen.move_child(plate, 0)
		# Sozinho cabe o nome inteiro. Em grupo vale o curto, o mesmo do menu.
		var full: String = enemy.data.display_name
		plate.show_name(full if battle.enemies.size() == 1 else full.get_slice(" ", 0))
		_plates.append(plate)


func _show_icon(icon: Texture2D) -> void:
	_icon_box.visible = icon != null
	_icon.texture = icon


func plate(index: int) -> EnemyPlate:
	return _plates[index]


## is_big: a placa vai para o lado, para não cobrir a cabeça de quem ocupa a tela toda.
## side: ponta direita do desenho dele.
func place_plate(index: int, head: Vector3, is_big: bool = false, side: Vector3 = Vector3.ZERO) -> void:
	var place: Vector2 = (_to_screen(head) - Vector2(60, PLATE_RISE)).round()
	if is_big:
		place = beside(_to_screen(side).x, _plates[index].text_width())
		_plates[index].bar_width = PLATE_ROOM
	place = inside_screen(place, _plates[index].text_width(), _plates[index].marks_height())
	for i: int in index:
		var other: EnemyPlate = _plates[i]
		place = clear_of(place, _plates[index].text_width(), other.position, other.text_width())
	_plates[index].position = place


## Encostada na direita do inimigo.
static func beside(side: float, width: float) -> Vector2:
	return Vector2(side + maxf(width, PLATE_ROOM) * 0.5 - 60.0 + PLATE_GAP, PLATE_BESIDE_TOP).round()


## Nome comprido não sai pela esquerda, nem a placa por cima. above: o que ela tem acima do nome.
static func inside_screen(place: Vector2, width: float, above: float = 0.0) -> Vector2:
	return Vector2(maxf(place.x, width * 0.5 - 60.0 + PLATE_SIDE), maxf(place.y, PLATE_SIDE + above))


## Afasta a placa para a esquerda quando o texto dela encostaria no da vizinha da direita.
static func clear_of(place: Vector2, width: float, other: Vector2, other_width: float) -> Vector2:
	if width <= 0.0 or other_width <= 0.0 or place.x > other.x or absf(place.y - other.y) >= PLATE_HEIGHT:
		return place
	return Vector2(minf(place.x, other.x - (width + other_width) * 0.5 - PLATE_GAP), place.y)


func say(text: String) -> void:
	_message.text = text
	_message_box.visible = text != ""
	_message_box.size.y = MESSAGE_HEIGHT + (_message.get_line_count() - 1) * LINE_STEP
	_message_box.queue_redraw()


## O herói fala sem parar a luta. Devolve quanto tempo a frase fica.
func speak(text: String, head: Vector3) -> float:
	return _balloon.say(text, _to_screen(head))


## Abre o anel do No Ponto. Devolve quanto o golpe espera antes de começar.
func open_ring(seconds: float, pace: float, unit: BattleUnit) -> float:
	return _ring.begin(seconds, pace, func() -> Vector2: return _to_screen(unit.point(0.5)))


## Na hora em que o golpe acerta: o botão foi apertado no ponto?
func close_ring() -> bool:
	return await _ring.land()


## Com a luta acelerada, o balão ainda dá tempo de ler e o anel mantém a janela.
func set_pace(pace: float) -> void:
	_balloon.pace = pace
	_ring.pace = pace


## turns: quantos o fogo ainda dura.
func show_floor(state: FloorData.State, turns: int) -> void:
	_floor_box.visible = state != FloorData.State.CLEAN
	_floor.text = FIRE_TEXT % turns if state == FloorData.State.FIRE else OIL_TEXT
	_floor.add_theme_color_override("font_color", EnemyPlate.HEAVY if state == FloorData.State.FIRE else BattleMenu.MUTED)


func pop_number(place: Vector3, text: String, color: Color, is_big: bool = false) -> void:
	var label := Label.new()
	label.text = text
	label.size = Vector2(80, 8)
	label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	label.add_theme_color_override("font_color", color)
	label.add_theme_color_override("font_outline_color", INK)
	label.add_theme_constant_override("outline_size", 4)
	label.position = (_to_screen(place) - Vector2(40, 0)).round()
	label.pivot_offset = Vector2(40, 8)
	_screen.add_child(label)
	if is_big:
		label.scale = Vector2.ONE * 3.0
		var shrink: Tween = label.create_tween()
		shrink.tween_interval(0.08)
		shrink.tween_property(label, "scale", Vector2.ONE * 2.0, 0.1)
	var tween: Tween = label.create_tween()
	tween.tween_property(label, "position:y", label.position.y - NUMBER_RISE, 0.5)
	tween.tween_interval(0.25)
	tween.tween_callback(label.queue_free)


## Mostra o fim da luta e espera o jogador confirmar.
func show_ending(title: String, text: String, hint: String = "{accept} Continuar") -> void:
	say("")
	_ending_title.text = title
	_ending_text.text = text
	_ending_hint.raw = hint
	# O painel cresce com o que a luta deixou.
	var extra: float = maxi(0, text.count("\n") + 1 - ENDING_LINES) * ENDING_LINE_HEIGHT
	_ending.size.y = _ending_height + extra
	_ending_hint.position.y = _ending_hint_top + extra
	_ending.show()
	_is_waiting = true
	await continued
	_ending.hide()


func _unhandled_input(event: InputEvent) -> void:
	if not _is_waiting:
		return
	if event.is_action_pressed("ui_accept") or event.is_action_pressed("interact"):
		_is_waiting = false
		get_viewport().set_input_as_handled()
		continued.emit()


func _point_at(index: int) -> void:
	for i: int in _plates.size():
		_plates[i].is_targeted = i == index


func _to_screen(place: Vector3) -> Vector2:
	return (_camera.unproject_position(place) - offset) / scale
