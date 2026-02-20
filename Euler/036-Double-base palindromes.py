from Euler_Functions import palindromic


def palindromic_double(number):
    number_double = str(bin(number))[2:]
    number_double_reversed = ''
    digits = len(number_double)
    for i in range(1, len(number_double) + 1):
        number_double_reversed += number_double[-i]
    if number_double == number_double_reversed:
        return True
    else:
        return False


s = 0
for n in range(1, 1_000_000):
    if palindromic(n) and palindromic_double(n):
        s += n
        print(n, bin(n))
print(s)
