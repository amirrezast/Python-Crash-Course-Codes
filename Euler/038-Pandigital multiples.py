from Euler_Functions import is_pandigital


def concatenated_9_num(number):
    m = 1
    flag = False
    concatenated_number = ""
    while len(concatenated_number) < 9:
        concatenated_number += str(m * number)
        if len(concatenated_number) > 9:
            break
        if len(concatenated_number) == 9:
            flag = True
            break
        m += 1
    if flag:
        return int(concatenated_number)
    else:
        return False


n = 1
concatenated_list = []
while True:
    if n * 2 > 1_000_000:
        break
    if is_pandigital(concatenated_9_num(n), 9):
        concatenated_list.append(concatenated_9_num(n))
        print(concatenated_9_num(n))
    n += 1
concatenated_list.sort()
print(concatenated_list[-1])
