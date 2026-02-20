def is_prime(number):
    if number == 2:
        return True
    elif number <= 1 or number % 2 == 0:
        return False
    else:
        for num in range(3, int(number ** (1 / 2)) + 1, 2):
            if number % num == 0:
                return False
        return True


def factorial(number):
    m = 1
    for n in range(1, number + 1):
        m *= n
    return m


def permutation(numbers):
    if len(numbers) == 1:
        yield numbers
    else:
        for i in range(len(numbers)):
            first = numbers[i]
            other = numbers[:i] + numbers[i + 1:]
            for j in permutation(other):
                yield [first] + j


def num_rotation(numbers):
    for num in range(len(numbers)):
        a = numbers.pop()
        numbers.insert(0, a)
        yield numbers


def digits_sum(number):
    number_copy = str(number)
    s = 0
    for d in number_copy:
        s += int(d)
    return s


def palindromic(number):
    number_copy = number
    number_reversed = 0
    ten_power = len(str(number)) - 1
    while number_copy:
        number_reversed += (number_copy % 10) * (10 ** ten_power)
        number_copy //= 10
        ten_power -= 1
    if number == number_reversed:
        return True
    else:
        return False


def revers_num(number):
    number_copy = number
    number_reversed = 0
    ten_power = len(str(number)) - 1
    while number_copy:
        number_reversed += (number_copy % 10) * (10 ** ten_power)
        number_copy //= 10
        ten_power -= 1
    return number_reversed


def is_pandigital(number, digits):
    flag = True
    for d in range(1, digits + 1):
        if str(number).count(str(d)) != 1:
            flag = False
            break
    if flag:
        return True
    else:
        return False


def choose(numbers, digits):
    if digits == 1:
        for i in range(len(numbers)):
            yield [numbers[i]]
    else:
        for i in range(len(numbers)):
            first = numbers[i]
            other = numbers[i + 1:]
            new_digits = digits - 1
            for j in choose(other, new_digits):
                yield [first] + j


def choose_2(numbers, digits):
    if digits == 1:
        for i in range(len(numbers)):
            yield [numbers[i]]
    else:
        new_digits = digits - 1
        for i in range(len(numbers)):
            for j in choose_2(numbers, new_digits):
                yield [numbers[i]] + j


def choose_3(numbers, digits):
    if digits == 1:
        for i in range(len(numbers)):
            yield [numbers[i]]
    else:
        new_digits = digits - 1
        for i in range(len(numbers)):
            first = numbers[i]
            other = numbers[i:]
            for j in choose_3(other, new_digits):
                yield [first] + j


def is_triangle_number(x):
    if ((2 * x + 1 / 4) ** (1 / 2) - 1 / 2) % 1 == 0:
        return True
    else:
        return False


def is_square(x):
    if x ** (1 / 2) % 1 == 0:
        return True
    else:
        return False


def is_pentagon_number(x):
    if (((24 * x + 1) ** (1 / 2) + 1) / 6) % 1 == 0:
        return True
    else:
        return False


def is_hexagonal(x):
    if ((((2 * x + 0.25) ** (1 / 2)) + 0.5) * 0.5) % 1 == 0:
        return True
    else:
        return False


def is_heptagonal(x):
    if ((((10 * x + 2.25) ** (1 / 2)) + 1.5) * 0.2) % 1 == 0:
        return True
    else:
        return False


def is_octal(x):
    if ((((3 * x + 1) ** (1 / 2)) + 1) / 3) % 1 == 0:
        return True
    else:
        return False
