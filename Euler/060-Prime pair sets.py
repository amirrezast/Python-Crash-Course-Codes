from Euler_Functions import is_prime


def permutation(string):
    if len(string) == 1:
        yield str(string[0])
    else:
        for i in range(len(string)):
            first = str(string[i])
            other = string[:i] + string[i + 1:]
            for j in permutation(other):
                yield first + j


def next_prime(ex_prime):
    next_p = ex_prime + 1
    while True:
        if is_prime(next_p):
            break
        next_p += 1
    return next_p


prime_ha = [2, 3, 5, 7, 11]


def prime_sets(primes, sets):
    if sets == 2:
        flg = True
        for pp in permutation(primes):
            if not is_prime(int(pp)):
                flg = False
                break
        if flg:
            yield primes
        else:
            yield
    elif not primes:
        yield
    else:
        set_primes = []
        for prime in primes[:-1]:
            flag = True
            for perm in permutation([prime, primes[-1]]):
                if not is_prime(int(perm)):
                    flag = False
                    break
            if flag:
                set_primes.append(prime)
        if set_primes:
            new_sets = sets - 1
            for i in range(len(set_primes) - 1):
                set_of_primes = set_primes[:len(set_primes) - i]
                for j in prime_sets(set_of_primes, new_sets):
                    if j:
                        yield [primes[-1]] + j


fl = False
while True:
    for a in prime_sets(prime_ha, 5):
        if a:
            print(sum(a))
            print(a)
            fl = True
            break
    if fl:
        break
    prime_ha.append(next_prime(prime_ha[-1]))
