n = 1
while True:
    x = sorted(str(n))
    x_2 = sorted(str(2 * n))
    x_3 = sorted(str(3 * n))
    x_4 = sorted(str(4 * n))
    x_5 = sorted(str(5 * n))
    if x == x_2 and x_2 == x_3 and x_3 == x_4 and x_4 == x_5:
        print(n)
        break
    n += 1
