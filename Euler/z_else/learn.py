def permutations(a):
    if len(a) == 1:
        yield a
    else:
        for i in range(len(a)):
            rest = a[:i] + a[i+1:]
            for p in permutations(rest):
                yield [a[i]] + p


index = 0
for k in permutations([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]):
    index += 1
    if index == 1000000:
        print(k)
        break
