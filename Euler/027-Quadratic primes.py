from Euler_Functions import is_prime


def quadratic(a, b, n):
    return n ** 2 + a * n + b


a_b = []
max_prime = 0
for a in range(-1000, 1001):
    print(a)
    for b in range(-1000, 1001):
        n = 0
        count_prime = 0
        while True:
            flag = is_prime(quadratic(a, b, n))
            if flag:
                n += 1
                count_prime += 1
            else:
                break
        if count_prime > max_prime:
            max_prime = count_prime
            a_b = [a, b]

print(a_b)
print(a_b[0] * a_b[1])

exit(input("Press ENTER to exit."))
