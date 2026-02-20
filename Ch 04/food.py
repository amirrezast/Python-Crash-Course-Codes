my_foods = ['pizza', 'chips', 'cake', 'strawberry', 'sandwich']
friend_foods = my_foods[:]
friend_foods.insert(0, 'ice cream')
my_foods.append('kebab')

print(f'My favorite foods are:\n\t{my_foods}')
for food in my_foods:
    print(food)
print(f'\n My friend favorite foods are:\n\t{friend_foods}')
for food in friend_foods:
    print(food)
