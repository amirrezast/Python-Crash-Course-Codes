def make_game(title, manufacturer, **game_info):
    game_info["Title"] = title.upper()
    game_info["Manufacturer"] = manufacturer.title()
    return game_info


pvz = make_game("PVZ", "pop cop", age = "+7", info = "Plants killing zombies")
print(pvz)
