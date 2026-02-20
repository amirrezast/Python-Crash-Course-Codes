favorite_numbers = {
    "ali": [8, 895, 889, 82, 84, 87],
    "amzin": [10, 1000, 10000, 100000],
    "amirrezast": [7, 73, 75, 777, 7893],
    "ostad": [6, 66, 65, 649, 64],
    "malek": [4, 44, 444, 4444],
}

for person, numbers in favorite_numbers.items():
    print(f"{person.title()} favorite number is: ")
    for number in numbers:
        print("\t", number)
