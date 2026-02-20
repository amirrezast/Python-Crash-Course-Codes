def get_sum_file(filename):
    while True:
        try:
            with open(filename) as file:
                numbers = file.readlines()
        except FileNotFoundError:
            filename = input(f"{filename} doesn't exist\nCorrect name: ")
        else:
            s = 0
            for number in numbers:
                s += int(number)
            print(s)
            break


s = 0
n = 1
number = None
while True:
    flag = True
    try:
        while True:
            number = input(f"Number({n}): ")
            if number == "-1":
                print(s)
                flag = False
                break
            s += int(number)
            n += 1
    except ValueError:
        if n == 1:
            number += ".txt"
            get_sum_file(number)
            flag = False
        else:
            pass
    if not flag:
        break
