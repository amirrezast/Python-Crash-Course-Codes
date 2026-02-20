from Euler_Functions import is_prime


def spiral_diagonals(diagonals, n):
    new_diagonals = []
    last = diagonals[-1]
    for m in range(1, 5):
        new_diagonals.append(last + (n - 1) * m)
    return new_diagonals


di = [3, 5, 7, 9]
all_numbers = 5
primes = 3
x = 5
while True:
    di = spiral_diagonals(di, x)
    all_numbers += 4
    for num in di:
        if is_prime(num):
            primes += 1
    percent = primes/all_numbers
    print(x, percent)
    if percent < 1/10:
        break
    x += 2
