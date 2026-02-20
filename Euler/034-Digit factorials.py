import time
from Euler_Functions import factorial

start = time.time()
for number in range(1, 2540160):
    s = 0
    for d in str(number):
        s += factorial(int(d))
    if s == number:
        print(number)

end = time.time()

print(end - start)
