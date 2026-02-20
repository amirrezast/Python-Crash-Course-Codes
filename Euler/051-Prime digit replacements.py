from Euler_Functions import choose, choose_3, permutation, is_prime

zero_nine = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
x = [0, 1, 2, 3]
while True:
    flag = False
    indexes = x[:]
    for n_part in range(1, len(indexes)):
        for parts in choose(indexes, n_part):
            indexes_copy = indexes[:]
            for p in parts:
                indexes_copy.remove(p)
            for chosen in choose_3(zero_nine, len(indexes_copy)):
                for perm in permutation(chosen):
                    per = perm[:]
                    list_of_primes = []
                    new_number = x[:]
                    if per[0] == 0 and 0 in indexes_copy:
                        continue
                    for ind in indexes_copy:
                        new_number[ind] = per[0]
                        per.pop(0)
                    for num in range(0, 10):
                        if num == 0 and 0 in parts:
                            continue
                        else:
                            number = ""
                            for p in parts:
                                new_number[p] = num
                            for n in new_number:
                                number += str(n)
                            number = int(number)
                            if is_prime(number):
                                list_of_primes.append(number)
                    if len(list_of_primes) >= 3:
                        print(list_of_primes)
                    if len(list_of_primes) == 8:
                        print(list_of_primes)
                        flag = True
                        break
                if flag:
                    break
            if flag:
                break
        if flag:
            break
    if flag:
        break
    x.append(x[-1] + 1)
