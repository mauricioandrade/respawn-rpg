class_name HiddenPlaceData
extends Resource
## Um lugar escondido que qualquer herói abre com a própria habilidade. Um .tres por lugar em data/places/.

@export var id: StringName
@export var coins: int
## Dois quadros: fechado e aberto.
@export var picture: Texture2D
@export var open_sound: AudioStream
## O que alguém deixou ali dentro.
@export var thing: Texture2D
@export var found: DialogueData


## Os que já foram abertos nesta campanha.
static func found_among(places: Array[HiddenPlaceData], progress: HeroProgress) -> int:
	return places.filter(func(place: HiddenPlaceData) -> bool: return progress.is_cleared(place.id)).size()
