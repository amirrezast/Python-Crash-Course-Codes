users = {
    "amirrezast": {
        "name": "amirreza",
        "last": "kazemi",
        "location": "tehran",
    },
    "parsast": {
        "name": "parsa",
        "last": "kazemi",
        "location": "tehran",
    },
    "manga_f": {
        "name": "manga",
        "last": "froshian",
        "location": "japan",
    }
}



for user, user_info in users.items():
    print(f"\t{user}")
    for value in user_info.values():
        print(value)
