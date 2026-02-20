list_1 = []
for a in range(2, 101):
    for b in range(2, 101):
        list_1.append(a ** b)

list_2 = list(set(list_1))
print(len(list_2))

exit(input("Press ENTER to exit."))
