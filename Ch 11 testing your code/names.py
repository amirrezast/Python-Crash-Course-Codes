from name_function import get_fullname

while True:
    firstname = input("First Name: ")
    if firstname.lower() == "q":
        break
    lastname = input("Last Name: ")
    if lastname.lower() == "q":
        break
    print(get_fullname(firstname, lastname))
