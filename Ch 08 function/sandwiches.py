def make_sandwich(*ingredients):
    print(f"Making {ingredients[0].upper()}-Sandwich")
    for ingredient in ingredients:
        print(f"\t-adding: {ingredient.title()}")


make_sandwich("pepperoni", "cheese", "mushroom")
make_sandwich("cheese", "tomato")
