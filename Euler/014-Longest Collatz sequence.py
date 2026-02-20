chain_list = []
for number in range(1, 1_000_000):
    chain = 0
    while number != 1:
        if number % 2 == 0:
            number = number / 2
            chain += 1
        else:
            number = (3 * number) + 1
            chain += 1
    chain_list.append(chain)

sorted_chain_list = sorted(chain_list)
print(sorted_chain_list[-1])
print(chain_list.index(sorted_chain_list[-1]) + 1)

exit(input("Press ENTER to exit."))
