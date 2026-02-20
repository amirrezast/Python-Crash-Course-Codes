from Euler_Functions import palindromic, revers_num


def iteration(number):
    return number + revers_num(number)


def iterations(number, n):
    if n == 1:
        yield iteration(number)
    else:
        new_n = n - 1
        new_number = iteration(number)
        yield new_number
        for it in iterations(new_number, new_n):
            yield it


lychrel = 0
for numb in range(10_000):
    flag = True
    for itera in iterations(numb, 50):
        if palindromic(itera):
            flag = False
            break
    if flag:
        lychrel += 1
print(lychrel)
