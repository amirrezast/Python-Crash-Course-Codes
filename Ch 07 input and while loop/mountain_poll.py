from urllib import response


responses = {}

polling_active = True
while polling_active:
    name = input("Your name: ")
    mountain = input("Mountain You like to climb: ")
    responses[name] = mountain

    repeat = input("Would you like to let others respons? ")
    if repeat == "no":
        polling_active = False

for name in responses.keys():
    print(f"{name.title()} like to climb {responses[name].title()}")
