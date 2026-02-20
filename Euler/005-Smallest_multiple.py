from Euler_Functions import is_prime

# number = 20
# while True:
#     flag = True
#     for n in [16, 9, 5, 7, 11, 13, 17, 19]:
#         if (number % n) != 0:
#             flag = False
#             number += 20
#             print(number)
#             break
#     if flag:
#         print(number)
#         break
# print(number)
#
# input('>')

list_n = []
for num in range(1, 21):
    if is_prime(num):
        n = num
        while True:
            if num * n <= 20:
                num *= n
            else:
                break
        list_n.append(num)

m = 1
for number in list_n:
    m *= number
print(m)
