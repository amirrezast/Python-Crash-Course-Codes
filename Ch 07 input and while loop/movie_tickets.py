while True:
    age = input("Age: ")
    if age == "quit":
        break
    age = int(age)
    if age < 3:
        print('FREE Ticket')
    elif age < 12:
        print('Ticket price = 10')
    elif age >= 12:
        print('Ticket price = 15')
 