from Euler_Functions import is_prime, permutation, choose, choose_3

digits = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
for nums in choose_3(digits, 4):
    chosen = []
    temporary = []
    for per in permutation(nums):
        if per[0] != 0 and per not in temporary:
            temporary.append(per)
            chosen.append(per)
    for c in choose(chosen, 3):
        numbers = []
        for index in c:
            num = ""
            for i in index:
                num += str(i)
            numbers.append(int(num))
        numbers.sort()
        if numbers[1] - numbers[0] == numbers[2] - numbers[1]:
            flag = True
            for n in numbers:
                if not is_prime(n):
                    flag = False
                    break
            if flag:
                print(numbers)
