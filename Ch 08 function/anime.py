from unicodedata import name


def build_anime(title, artist=None, n=None):
    anime = {
        "Anime Name": title.title(),
    }
    if artist:
        anime["Artist"] = artist.title()
    if n:
        anime["Episodes"] = n
    return anime


anime_list = [["jojo", "araki", ''], [
    "one piece", "oda", 1000], ["watamote", '', 13]]

for an in anime_list:
    print(build_anime(an[0], an[1], an[2]))

while True:
    name = input("Anime Name: ")
    artist = input("Mangaka: ")
    episode = input("Episodes: ")
    print(build_anime(name, artist, episode))
    
    ongo = input("Continue?(Y/N) ")
    if ongo.lower() == "n":
        break