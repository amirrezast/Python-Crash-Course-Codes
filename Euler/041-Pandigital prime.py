from Euler_Functions import is_prime, is_pandigital

for i in range(8):
    flag = False
    for number in range(10 ** (7 - i - 1), 10 ** (7 - i)):
        if is_pandigital(number, len(str(number))):
            if is_prime(number):
                flag = True
                print(number)
    if flag:
        break

