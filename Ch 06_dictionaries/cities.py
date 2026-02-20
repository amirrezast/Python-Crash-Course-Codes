cities = {
    "rash": {
        "country": "iran",
        "approximate population": 1_000_000,
        "fact": "bitchy people, high price",
    },
    "tehran": {
        "country": "iran",
        "approximate population": 8_000_000,
        "fact": "bitchy people, medium price",
    },
    "tokyo": {
        "country": "japan",
        "approximate population": 13_000_000,
        "fact": "people, tiny dick, black pussy",
    },
}

for city, info in cities.items():
    print(city)
    
    for i, o in info.items():
        print(f"\t{i}: {o}")