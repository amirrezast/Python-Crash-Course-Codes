pizza = {
    "crust": "thick",
    "topping": ['mashroom', 'peperoni', 'extra cheese'],
}

print(f"you ordered a {pizza['crust']}-crust"
      "\nwhth following topping:")
for top in pizza["topping"]:
    print('\t', top)
    