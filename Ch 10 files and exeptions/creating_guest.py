while True:
    user_name = input("Name: ")
    if user_name == "end":
        break
    print(f'Hello {user_name.title()}\n')
    with open("User_Names.txt", 'a') as users:
        users.write(f'{user_name.lower()}\n')
