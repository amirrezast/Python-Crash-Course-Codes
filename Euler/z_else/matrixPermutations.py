
from itertools import permutations


def matrixPermutations(a, b):
    if len(a) == 1:
        # print(a)
        yield a

    elif len(a) % b == 0:
        # print(a)
        for i in range(len(a)):
            row_starter = a[i]
            others = a[:i] + a[i + 1:]
            if len(others) == 1:
                yield others
            # print("row_starter:", row_starter)
            for o in range(len(others) - (b-1)):
                for j in matrixPermutations(others[o:o + (b - 1)], b):
                    yield [row_starter] + j
                    for jj in matrixPermutations(others[o + (b - 1):], b):
                        yield [row_starter] + jj

    else:
        for k in range(len(a)):
            this = a[k]
            that = a[:k] + a[k+1:]
            # print("this:", this)
            for l in matrixPermutations(that, b):
                yield [this]+l


# 4, 5, 6, 7, 8
for k in matrixPermutations([0, 1, 2, 3, ], 2):
    print(k)
