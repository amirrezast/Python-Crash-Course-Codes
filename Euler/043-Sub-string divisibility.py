def permutations(a):
    if len(a) == 1:
        yield a
    elif len(a) == 10:
        for i in range(len(a)):
            if a[i] == 0:
                continue
            rest = a[:i] + a[i + 1:]
            for p in permutations(rest):
                yield [a[i]] + p
    else:
        for i in range(len(a)):
            rest = a[:i] + a[i + 1:]
            for p in permutations(rest):
                yield [a[i]] + p


s = 0
primes = [2, 3, 5, 7, 11, 13, 17]
for i in permutations([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]):
    number = ""
    for j in i:
        number += str(j)
    flag = True
    for d in range(1, 8):
        if int(number[d:d + 3]) / primes[d-1] != int(number[d:d + 3]) // primes[d - 1]:
            flag = False
            break
    if flag:
        s += int(number)
        print(number)
print(s)
