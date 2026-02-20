from Euler_Functions import is_prime

s = 0
for number in range(1, 2_000_000):
    if is_prime(number):
        s += number
print(s)

input('>')
