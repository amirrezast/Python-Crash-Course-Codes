# pylint:disable=E0001
abundant_number = []
nsotan = []  # non sum of two abundant numbers
sotan = []  # sum of two abundant numbers
z = 28123
for number in range(1, z + 1):
    s = 0
    for n in range(1, int(number/2)+1):
        if number % n == 0:
            s += n
    if s > number:
        abundant_number.append(number)
        for i in abundant_number:
            if i + number > z:
                break
            sotan.append(i + number)
    if number % 1000 == 0:
        print(number)
sotan = [number for number in set(sotan)]
for number in range(1, z+1):
    if number not in sotan:
        nsotan.append(number)
print(sotan)
print(nsotan)
print(sum(nsotan))

exit(input("Press ENTER to exit."))
