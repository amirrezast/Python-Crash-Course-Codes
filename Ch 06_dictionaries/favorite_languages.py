favorite_programming_languages = {
    "amirreza": "python",
    "parsa": "python",
    "ostad": "google",
    "malihe": "c++",
}

name_list = ["ali", "malek", "hojat"]
for person in favorite_programming_languages:
    print(f"{person.title()}'s favorite programming language is "
          f"{favorite_programming_languages[person].upper()}")
    name_list.append(person)


for name, language in favorite_programming_languages.items():
    print(f"{name.title()}'s favorite programming language is {language.upper()}")

for name in name_list:
    if name in favorite_programming_languages:
        print(f"{name} loves {favorite_programming_languages[name]}")
        continue
    print(f"choose a side bitch {name}")
