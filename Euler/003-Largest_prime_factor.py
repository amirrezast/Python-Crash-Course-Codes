x = 600851475143
a = 2
prime_number_list = []
for i in range(a, x):
    if (x % i) == 0:
        flag = True
        for n in range(2, i):
            if (i % n) == 0:
                flag = False
                break
        if flag:
            x = x/i
            a = i + 1
            prime_number_list.append(i)
    print(i)
    print(prime_number_list)
    print(x)
    if x == 1:
        break
print(71 * 839 * 1471 * 6857)
print(600851475143)
print(f"\n\n\tLargest prime number is: [{prime_number_list[-1]}]")

input('>')
