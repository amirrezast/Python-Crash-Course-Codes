triangular_number = 1
while True:
    number = 0
    divisors = 0
    for n in range(triangular_number + 1):
        number += n
    for num in range(1, int(number**(1/2)) + 1):
        if number % num == 0:
            divisors += 2
    print(n, '_', number, ':', divisors)
    if divisors >= 100:
        break
    triangular_number += 1

input('>')
