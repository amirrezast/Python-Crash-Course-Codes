number = 2 ** 1000
s = 0
while number >= 10:
    s = s + (number % 10)
    number = number // 10
s += number
print(s)

exit(input("Press ENTER to exit."))
