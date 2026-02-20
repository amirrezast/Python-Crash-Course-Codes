from Euler_Functions import is_prime

# st_prime_number = 1
# number = 3
# while st_prime_number != 10001:
#     flag = True
#     for n in range(2, number):
#         if number % n == 0:
#             number += 2
#             flag = False
#             break
#     if flag:
#         print(st_prime_number + 1, ':', number)
#         number += 2
#         st_prime_number += 1

st_prime = 0
n = 1
while True:
    if is_prime(n):
        st_prime += 1
        print(st_prime, ":", n)
    if st_prime == 10001:
        print(n)
        break
    n += 1

input('>')
