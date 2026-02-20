from Euler_Functions import is_prime

primes = []
for p in range(1, 500_000):
    if is_prime(p):
        primes.append(p)

most_consecutive = [[], []]
for i in range(len(primes)):
    terms = []
    for j in range(i, len(primes)):
        terms.append(primes[j])
        if sum(terms) > 1_000_000:
            break
        if is_prime(sum(terms)) and len(terms) >= len(most_consecutive[-1]):
            most_consecutive[0] = [sum(terms)]
            most_consecutive[-1] = terms[:]
print(most_consecutive)
