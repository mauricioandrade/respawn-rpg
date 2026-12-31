class_name DialogueBox
extends PixelPanel
## Caixa de fala: retrato, nome e texto que aparece letra por letra.

const LETTERS_PER_SECOND: float = 45.0
## Um toque a cada tantas letras.
const LETTERS_PER_SOUND: int = 4
## Sem retrato, o texto ocupa também o lugar dele.
const TEXT_X: float = 112.0
const TEXT_X_ALONE: float = 14.0

var _letters: float = 0.0
var _sound: AudioStream
var _pitch: float = 1.0

@onready var _portrait: TextureRect = $Portrait
@onready var _name: Label = $SpeakerName
@onready var _text: Label = $Text


func show_speaker(speaker: SpeakerData, text: String) -> void:
	_show_line(speaker.display_name, speaker.portrait, text, speaker.letter_sound, speaker.letter_pitch)


func show_hero(hero: HeroData, in_earth_clothes: bool, text: String) -> void:
	_show_line(hero.display_name, hero.portrait_for(in_earth_clothes), text, hero.letter_sound, hero.letter_pitch)


func _show_line(speaker: String, portrait: Texture2D, text: String, sound: AudioStream, pitch: float) -> void:
	_sound = sound
	_pitch = pitch
	_letters = 0.0
	_portrait.texture = portrait
	_name.text = speaker
	_text.text = Controls.text(text)
	_text.visible_characters = 0
	for label: Label in [_name, _text]:
		label.offset_left = TEXT_X if portrait != null else TEXT_X_ALONE
	show()


## Primeiro completa o texto; já completo, devolve true: pode seguir.
func advance() -> bool:
	if _text.visible_characters < _text.text.length():
		_letters = _text.text.length()
		_text.visible_characters = _text.text.length()
		return false
	return true


func _process(delta: float) -> void:
	if visible:
		_letters += LETTERS_PER_SECOND * delta
		var before: int = _text.visible_characters
		_text.visible_characters = mini(int(_letters), _text.text.length())
		if _text.visible_characters / LETTERS_PER_SOUND > before / LETTERS_PER_SOUND:
			AudioBus.play(_sound, 0.0, true, _pitch)
