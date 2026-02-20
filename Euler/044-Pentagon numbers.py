def n_pentagon_number(number):
    return int(number * (3 * number - 1) / 2)


def is_pentagon_number(number):
    if ((24 * number + 1) ** (1 / 2) + 1) / 6 == int(((24 * number + 1) ** (1 / 2) + 1) / 6):
        return True
    else:
        return False


pentagons = []
n = 1
while True:
    pentagons.append(n_pentagon_number(n))
    flag = False
    for i in range(0, n - 1):
        if is_pentagon_number(pentagons[-1] + pentagons[i]) and is_pentagon_number(pentagons[-1] - pentagons[i]):
            print(pentagons[-1], pentagons[i], pentagons[-1] - pentagons[i])
            flag = True
            break
        if flag:
            break
    if flag:
        break
    n += 1
