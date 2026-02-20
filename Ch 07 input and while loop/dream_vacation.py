dream_vacation = {}

while True:
    name = input("Your name: ")
    location = input("Your favorite location place: ")
    
    dream_vacation[name] = location
    
    repeat = input("Would you like this poll will be shown for others? ")
    if repeat == "no":
        break
    
for key, value in dream_vacation.items():
    print(f"{key.title()}, likes to go {value.upper()}")
