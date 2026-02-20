my_pizza = ['mushroom pizza', 'veg pizza', 'pepperoni', 'cheese']
your_pizza = my_pizza[:]
my_pizza.insert(0, 'beef')
your_pizza.append('tomato')
print(f'My favorite pizza are:\n\t{my_pizza}')
print(f'\nYour favorite pizza are :\n\t{your_pizza}')
