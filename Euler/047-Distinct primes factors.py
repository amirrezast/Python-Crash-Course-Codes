primes = [2]
num = 2
while True:
    print(num)
    factors = []
    for number in range(num, num + 4):
        n = number
        factors.append([])
        for i in primes:
            if n == 1:
                break
            elif n % i == 0:
                factors[-1].append(i)
                while n % i == 0:
                    n /= i
        if n != 1:
            primes.append(n)
            factors[-1].append(n)
            n /= n

    if factors[0] != factors[1] and factors[0] != factors[2]\
            and factors[0] != factors[3] and factors[1] != factors[2] and factors[1] != factors[3]\
            and factors[2] != factors[3]:
        flag = True
        for factor in factors:
            if len(factor) != 4:
                flag = False
                break
        if flag:
            print(factors)
            print(num)
            break
    num += 1
