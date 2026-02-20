def is_pentagon_number(number):
    if ((24 * number + 1) ** (1 / 2) + 1) / 6 == int(((24 * number + 1) ** (1 / 2) + 1) / 6):
        return True
    else:
        return False


def is_triangle_number(number):
    if (2 * number + 1 / 4) ** (1 / 2) - 1 / 2 == int((2 * number + 1 / 4) ** (1 / 2) - 1 / 2):
        return True
    else:
        return False


n = 1
count = 0
while True:
    num = n * (2 * n - 1)
    if is_triangle_number(num) and is_pentagon_number(num):
        count += 1
        print(num)
    if count == 3:
        break
    n += 1
