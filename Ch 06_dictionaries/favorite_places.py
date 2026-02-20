favorite_places = {
    "amirreza": ["italy", "japan", "sarcheshmeh"],
    "parsa": ["america", "tehran"],
    "manga froshian": ["japan"]
}

for name, places in favorite_places.items():
    print('\n', name)
    for place in places:
        print("\t", place)
