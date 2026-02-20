from Euler_Functions import is_prime


def r_right(number):
    if len(str(number)) != 1:
        return number // 10
    else:
        return False


def r_left(number):
    if len(str(number)) != 1:
        new_number = int(str(number)[1:])
        return new_number
    else:
        return False


truncatable_primes = []
n = 11
while True:
    if is_prime(n):
        r_num = n
        l_num = n
        flag = True
        while r_num:
            if not is_prime(r_num):
                flag = False
                break
            r_num = r_right(r_num)
        if flag:
            while l_num:
                if not is_prime(l_num):
                    flag = False
                    break
                l_num = r_left(l_num)
        if flag:
            print(n, "----------")
            truncatable_primes.append(n)
    n += 2
    if len(truncatable_primes) == 11:
        break
print(sum(truncatable_primes))
