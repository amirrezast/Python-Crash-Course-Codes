def make_pizza(size, *toppings):
    '''
    Print all toppings
    '''
    print(f"Making {size}-Pizza whith following toppings: ")
    for topping in toppings:
        print(f"-{topping.title()}")

