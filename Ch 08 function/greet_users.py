def greet_users(names):
    '''
    Printing a simple greeting
    '''
    for name in names:
        print(f"Hello, {name.title()}!")


users = ["amir", "parsa", "ostad", "manga froshian"]
greet_users(users)
