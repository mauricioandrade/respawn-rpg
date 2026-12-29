extends GutTest
## O casaco do Cogu: tudo cabe, tudo se compra e cada compra muda a lista.

var _shop: ShopUI
var _talk: ShopTalk = load("res://data/shops/cogu.tres")


func before_each() -> void:
	GameState.begin(load("res://data/heroes/mauricio.tres"), load("res://data/modes/aventura.tres"))
	GameState.saves = SaveRepository.new("user://test_loja")
	_shop = (load("res://scenes/ui/shop_ui.tscn") as PackedScene).instantiate()
	add_child_autofree(_shop)


func after_each() -> void:
	GameState.reset()
	GameState.saves = SaveRepository.new(GameState.SAVE_DIRECTORY)


func _open(number: int) -> void:
	_shop.open(load("res://data/shops/loja_%d.tres" % number), load("res://data/speakers/cogu.tres"), _talk)


func _row(title: String) -> int:
	return _shop._offers.find_custom(func(offer: ShopUI.Offer) -> bool: return offer.title.begins_with(title))


func test_everything_fits_in_every_shop() -> void:
	for keepsake: KeepsakeData in GameState.CONFIG.keepsakes:
		GameState.progress.carry(keepsake)
		for number: int in range(1, 6):
			_open(number)
			await wait_process_frames(1)
			var list: Control = _shop.get_node("Panel/List")
			assert_lte(_shop._labels.size() * ShopUI.ROW, int(list.size.y), "loja %d" % number)
			for i: int in _shop._labels.size():
				_shop._select(i)
				assert_lte((_shop.get_node("Panel/Details") as Label).get_line_count(), 3, _shop._labels[i].text)
				var label: Label = _shop._labels[i]
				assert_lt(label.get_minimum_size().x + _shop._prices[i].get_minimum_size().x, list.size.x)
			_shop._close()


func test_buying_changes_the_row() -> void:
	GameState.progress.coins = 1000
	GameState.progress.carry(GameState.CONFIG.keepsakes[0])
	_open(2)
	for title: String in ["Bolso Costurado", "Marmitex", "Costurar", "Costurar"]:
		_shop._select(_row(title))
		_shop._confirm()
	assert_eq(GameState.progress.coins, 1000 - 150 - 40 - 150 - 350)
	assert_eq(_shop._prices[_row("Bolso")].text, "Comprado")
	assert_eq(_shop._prices[_row("Marmitex")].text, "Na barriga")
	assert_eq(_shop._prices[_row("Costurar")].text, "No capricho")
	var coins: int = GameState.progress.coins
	_shop._select(_row("Bolso"))
	_shop._confirm()
	assert_eq(GameState.progress.coins, coins)


func test_first_shop_does_not_stitch() -> void:
	GameState.progress.carry(GameState.CONFIG.keepsakes[0])
	_open(1)
	assert_eq(_row("Costurar"), -1)


func test_buying_eating_and_stitching_sound_different() -> void:
	GameState.progress.coins = 1000
	GameState.progress.carry(GameState.CONFIG.keepsakes[0])
	_open(2)
	watch_signals(AudioBus)
	var sounds: Dictionary[String, AudioStream] = {
		"Bolso Costurado": ShopUI.BUY_SOUND, "Marmitex": ShopUI.EAT_SOUND, "Costurar": ShopUI.STITCH_SOUND,
	}
	for title: String in sounds:
		_shop._select(_row(title))
		_shop._confirm()
		assert_same(get_signal_parameters(AudioBus, "played")[0], sounds[title], title)
