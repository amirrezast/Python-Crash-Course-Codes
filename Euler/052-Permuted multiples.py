def choose(n, r):
    numerator = 1
    denominator = 1
    for i in range(n - r + 1, n + 1):
        numerator *= i
    for j in range(1, r + 1):
        denominator *= j
    return numerator / denominator


m = 0
for n in range(1, 101):
    n_list = [ns for ns in range(1, n + 1)]
    for r in n_list:
        if choose(n, r) >= 1_000_000:
            m += 1
print(m)
