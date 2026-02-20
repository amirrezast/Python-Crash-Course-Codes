def eu_maker(reversed_currency_list, eu_in_penny):
    for i in range(len(reversed_currency_list)):
        new_eu = eu_in_penny - reversed_currency_list[i][-1]
        new_currency_list = reversed_currency_list[i:]
        if new_eu < 0:
            continue
        elif new_eu == 0:
            yield [reversed_currency_list[i][-1]]
        else:
            for eu in eu_maker(new_currency_list, new_eu):
                yield [reversed_currency_list[i][-1]] + eu


uk_currency = {
    "P": 1,
    "2P": 2,
    "5P": 5,
    "10P": 10,
    "20P": 20,
    "50P": 50,
    "£1": 100,
    "£2": 200,
}
uk_currency_list = []
for key, value in uk_currency.items():
    uk_currency_list.insert(0, [key, value])

index = 0
for z in eu_maker(uk_currency_list, 200):
    print(z)
    index += 1

print(index)

exit(input("Press ENTER to exit."))
