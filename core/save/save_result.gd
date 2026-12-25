class_name SaveResult
extends RefCounted
## Resultado de uma leitura. data só existe quando status é OK.

enum Status { OK, MISSING, CORRUPT, NEWER_VERSION }

var status: Status
var data: SaveData


func _init(result: Status, save_data: SaveData = null) -> void:
	status = result
	data = save_data
