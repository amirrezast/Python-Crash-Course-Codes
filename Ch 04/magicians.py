magicians = ['mohammad', 'joseph', 'esa', 'michel', 'houdini']
for magician in magicians:
    print(f"\t\t\tNice tricks {magician.upper()}")
    print(f"I'm looking forward for your redemption, {magician.title()}\n")
print("Thanks everyone, nice legacy")
print(f'\nFirst three are :\n\t{magicians[:3]}')
print(f'\nThree from middle of list are:\n\t{magicians[1:-1]}')
print(f'\nThree last of the list are:\n\t{magicians[-3:]}')
