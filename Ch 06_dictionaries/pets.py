edgar = {
    "name": "edgar",
    "owner": "pewdiepie",
    "kind": "dog"
}
maya = {
    "name": "maya",
    "owner": "marzia",
    "kind": "dog"
}
gorbe_nareh = {
    "name": "gorbe nareh",
    "owner": "parsa",
    "kind": "cat"
}
manga_froshian = {
    "name": "manga froshian",
    "owner": "amirreza",
    "kind": "God"
}

pets = [edgar, maya, gorbe_nareh, manga_froshian]

for pet in pets:
    print("\t", pet["name"].title())
    print(pet["owner"].title())
    print(pet["kind"].upper())
