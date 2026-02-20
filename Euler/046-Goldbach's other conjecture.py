from Euler_Functions import is_prime

not_primes_odd = 9
primes = [2]

while True:
    if primes[-1] < not_primes_odd:
        for p in range(primes[-1] + 1, not_primes_odd):
            if is_prime(p):
                primes.append(p)
    flag = False
    for prime in primes:
        for m in range(1, not_primes_odd):
            if prime + 2 * (m ** 2) > not_primes_odd:
                break
            if prime + 2 * (m ** 2) == not_primes_odd:
                flag = True
                break
        if flag:
            break
    if flag:
        n = not_primes_odd + 2
        while True:
            if not is_prime(n):
                not_primes_odd = n
                break
            else:
                n += 2
    else:
        print(not_primes_odd)
        break
