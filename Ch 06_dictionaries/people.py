from distutils.log import info


people = {
    "amirrezat": {
        "name": "amirreza",
        "last name": "kazemi",
        "age": 21,
        "city": "tehran",
    },
    "parsast": {
        "name": "parsa",
        "last name": "kazemi",
        "age": 11,
        "city": "tehran",
    },
    "ostad": {
        "name": "ah",
        "last name": "azin",
        "age": 21,
        "city": "rafsanjan",
    }

}
for person,info in people.items():
    print(f"\t{person}")
    for i in info.values():
        print(i)
        