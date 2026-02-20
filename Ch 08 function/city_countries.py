def city_country(city, country):
    return (f"{city.title()}, {country.title()}")


city_countries = {
    "tehran": "iran",
    "tokyo": "japan",
    "NewYork": "america",
    "milan": "italy"
}

for city, country in city_countries.items():
    print(city_country(city, country))
