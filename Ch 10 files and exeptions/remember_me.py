import json


def get_stored_username():
    file_name = "username.json"
    try:
        with open(file_name) as file:
            name = json.load(file)
    except FileNotFoundError:
        return None
    else:
        return name


def get_new_user():
    file_name = "username.json"
    name = input("What is your name? ")
    with open(file_name, "w") as file:
        json.dump(name, file)
    print(f"We'll remember your name {name.title()}")
    return name


def greet_user():
    """Greet the user by name"""
    username = get_stored_username()
    if username:
        is_correct = input(f"Are you {username.title()}?(y/n)")
        if is_correct == "n":
            get_new_user()
        else:
            print(f"Welcome back {username.title()}")
    else:
        get_new_user()


greet_user()
