def digits_sum(numbers):
    number_copy = str(numbers)
    s = 0
    for d in number_copy:
        s += int(d)
    return s


def choose_2(numbers, digits):
    if digits == 1:
        for i in range(len(numbers)):
            yield str(numbers[i])
    else:
        new_digits = digits - 1
        for i in range(len(numbers)):
            for j in choose_2(numbers, new_digits):
                yield str(numbers[i]) + j


def choose_string_cycling(s, cyc):
    copy_s = str(s)
    cycle_num = copy_s[-(len(copy_s) - cyc):]
    if cycle_num[0] == "0":
        return False
    else:
        for c in choose_2([0, 1, 2, 3, 4, 5, 6, 7, 8, 9], cyc):
            yield int(cycle_num + c)


def is_triangle_number(x):
    if ((2 * x + 1 / 4) ** (1 / 2) - 1 / 2) % 1 == 0:
        return (2 * x + 1 / 4) ** (1 / 2) - 1 / 2
    else:
        return False


def is_square(x):
    if x ** (1 / 2) % 1 == 0:
        return x ** (1 / 2)
    else:
        return False


def is_pentagonal(x):
    if (((24 * x + 1) ** (1 / 2) + 1) / 6) % 1 == 0:
        return ((24 * x + 1) ** (1 / 2) + 1) / 6
    else:
        return False


def is_hexagonal(x):
    if ((((2 * x + 0.25) ** (1 / 2)) + 0.5) * 0.5) % 1 == 0:
        return (((2 * x + 0.25) ** (1 / 2)) + 0.5) * 0.5
    else:
        return False


def is_heptagonal(x):
    if ((((10 * x + 2.25) ** (1 / 2)) + 1.5) * 0.2) % 1 == 0:
        return (((10 * x + 2.25) ** (1 / 2)) + 1.5) * 0.2
    else:
        return False


def is_octal(x):
    if ((((3 * x + 1) ** (1 / 2)) + 1) / 3) % 1 == 0:
        return (((3 * x + 1) ** (1 / 2)) + 1) / 3
    else:
        return False


def set_six(number, n_sets):
    if n_sets != 0:
        new_set = [[]]
        if is_triangle_number(number):
            new_set[0].append(["triangle"])
            new_set[0][-1].insert(0, is_triangle_number(number))
        if is_square(number):
            new_set[0].append(["square"])
            new_set[0][-1].insert(0, is_square(number))
        if is_pentagonal(number):
            new_set[0].append(["pentagonal"])
            new_set[0][-1].insert(0, is_pentagonal(number))
        if is_hexagonal(number):
            new_set[0].append(["hexagonal"])
            new_set[0][-1].insert(0, is_hexagonal(number))
        if is_heptagonal(number):
            new_set[0].append(["heptagonal"])
            new_set[0][-1].insert(0, is_heptagonal(number))
        if is_octal(number):
            new_set[0].append(["octagonal"])
            new_set[0][-1].insert(0, is_octal(number))
        if new_set[0]:
            new_set.append(str(number))
            new_n_sets = n_sets - 1
            for cc in choose_string_cycling(number, 2):
                flag = True
                for ss in set_six(cc, new_n_sets):
                    if new_n_sets == 0:
                        yield [[new_set[0][-1]], number, new_set[-1]]
                        flag = False
                        break
                    else:
                        if ss:
                            if ss[0]:
                                if len(ss[0]) == new_n_sets:
                                    yield [[new_set[0][-1]] + ss[0], number + ss[1],
                                           new_set[-1] + ss[-1][2:]]
                                else:
                                    yield
                            else:
                                yield
                        else:
                            yield
                if not flag:
                    break
        else:
            yield
    else:
        yield


for i in range(1000, 10000):
    for x in set_six(i, 6):
        if x:
            x[0].sort()
            x[0].reverse()
            if [y[-1] for y in x[0]] == ['triangle', 'square', 'hexagonal',
                                         'pentagonal', 'heptagonal', 'octagonal']:
                print(x)
