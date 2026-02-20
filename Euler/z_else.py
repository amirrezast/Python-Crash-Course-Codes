import time


def diophantine_solver(d):
    y = 1
    while True:
        x = (1 + d * (y ** 2)) ** (1 / 2)
        if x == int(x):
            return x, y
        else:
            y += 1


def is_square(number):
    if number ** (1 / 2) == int(number ** (1 / 2)):
        return True
    else:
        return False


t1 = time.time()
biggest_x = 0
for n in range(1, 30):
    print(n)
    if not is_square(n):
        x1 = diophantine_solver(n)[0]
        if x1 > biggest_x:
            biggest_x = x1
            print(biggest_x)
print(biggest_x)
t2 = time.time()
print(t2 - t1)
