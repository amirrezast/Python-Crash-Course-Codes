from Euler_Functions import num_rotation, is_prime


def circular_primes(b_number):
    for number in range(1, b_number + 1):
        if is_prime(number):
            flag = True
            num_list = []
            for num in str(number):
                num_list.append(int(num))
                if num == "0":
                    flag = False
            if flag:
                for per in num_rotation(num_list):
                    n = ''
                    for i in per:
                        n += str(i)
                    n = int(n)
                    if not is_prime(n):
                        flag = False
                        break
            if flag:
                yield number


index = 0
for z in circular_primes(1_000_000):
    print(z)
    index += 1

print(index)
