def digit_n_power(n):
    max_digit = 1
    max_digit_9 = "1"
    max_number = 0
    while max_digit * (9 ** n) >= 9 * int(max_digit_9):
        max_digit_9 += "1"
        max_digit += 1
        max_number = max_digit * (9 ** n)
    print(max_number)

    list_digit_n_power = []
    for i in range(1, max_number):
        s = 0
        for z in str(i):
            s += int(z) ** n
        if s == int(i):
            list_digit_n_power.append(s)
    return list_digit_n_power


print(digit_n_power(5))

exit(input("Press ENTER to exit."))
