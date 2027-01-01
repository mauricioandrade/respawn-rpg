class_name SettingsData
extends RefCounted
## Preferências de quem joga: tela e volumes. Valem para todas as campanhas.

const VERSION: int = 1
const MAX_VOLUME: int = 10

var is_fullscreen: bool = false
## A câmera da luta se aproxima e treme. Desligada, fica parada.
var moves_camera: bool = true
## Os golpes da luta passam no dobro da velocidade. Menus e falas não mudam.
var has_fast_battles: bool = false
## O anel do No Ponto aparece nos golpes. Desligado, a luta não pede o botão.
var has_timed_press: bool = true
## De 0 (mudo) a MAX_VOLUME.
var music: int = MAX_VOLUME:
	set(value):
		music = clampi(value, 0, MAX_VOLUME)
var effects: int = MAX_VOLUME:
	set(value):
		effects = clampi(value, 0, MAX_VOLUME)

## Som do lugar: pássaros, vento, relógio.
var ambience: int = MAX_VOLUME:
	set(value):
		ambience = clampi(value, 0, MAX_VOLUME)


func to_dictionary() -> Dictionary:
	return {"version": VERSION, "fullscreen": is_fullscreen, "music": music, "effects": effects, "ambience": ambience, "camera": moves_camera, "fast_battles": has_fast_battles, "timed_press": has_timed_press}


## O que faltar ou vier errado fica no padrão: preferência perdida não impede ninguém de jogar.
static func from_dictionary(content: Dictionary) -> SettingsData:
	var data := SettingsData.new()
	if content.get("fullscreen") is bool:
		data.is_fullscreen = content["fullscreen"]
	if content.get("camera") is bool:
		data.moves_camera = content["camera"]
	if content.get("fast_battles") is bool:
		data.has_fast_battles = content["fast_battles"]
	if content.get("timed_press") is bool:
		data.has_timed_press = content["timed_press"]
	if content.get("music") is float:
		data.music = int(content["music"])
	if content.get("effects") is float:
		data.effects = int(content["effects"])
	if content.get("ambience") is float:
		data.ambience = int(content["ambience"])
	return data


static func read(path: String) -> SettingsData:
	var parser := JSON.new()
	if not FileAccess.file_exists(path) or parser.parse(FileAccess.get_file_as_string(path)) != OK:
		return SettingsData.new()
	return from_dictionary(parser.data) if parser.data is Dictionary else SettingsData.new()


func write(path: String) -> Error:
	var file: FileAccess = FileAccess.open(path, FileAccess.WRITE)
	if file == null:
		return FileAccess.get_open_error()
	file.store_string(JSON.stringify(to_dictionary(), "\t"))
	return file.get_error()
