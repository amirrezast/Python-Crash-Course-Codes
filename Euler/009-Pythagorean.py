flag = False
for a in range(1, 1001):
    for b in range(a + 1, 1001):
        for c in range(b + 1, 1001):
            if a + b + c == 1000:
                if ((a ** 2) + (b ** 2)) == c ** 2:
                    flag = True
                    break
        if flag:
            break
    if flag:
        break
print(a, b, c)

input('>')
