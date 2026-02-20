import time


def diophantine(d, x, y):
    if x ** 2 - (d * (y ** 2)) == 1:
        return 1
    elif x ** 2 - (d * (y ** 2)) < 1:
        # print(x, x ** 2, d, y ** 2, x ** 2 - (d * (y ** 2)))
        return -1
    else:
        # print(x, x ** 2, d, y ** 2, x ** 2 - (d * (y ** 2)))
        return 0


def bigger_square(dm, ym):
    return int((dm * (ym ** 2)) ** (1 / 2)) + 1


def diophantine_solver(d):
    x = int(d ** (1 / 2)) + 1
    y = 1
    flag = False
    while flag != 1:
        flag = diophantine(d, x, y)
        if flag == -1:
            x = bigger_square(d, y)
        elif flag == 0:
            y += 1
    return x, y


def is_square(number):
    if number ** (1 / 2) == int(number ** (1 / 2)):
        return True
    else:
        return False


# print(5, diophantine_solver(5))
t1 = time.time()
n = 1
while n <= 100:
    if not is_square(n):
        print(n, diophantine_solver(n))
    n += 1
t2 = time.time()
print(t2 - t1)
