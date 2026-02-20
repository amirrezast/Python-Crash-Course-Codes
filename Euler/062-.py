# def permutation(numbers):
#     if len(numbers) == 1:
#         yield str(numbers[0])
#     else:
#         for i in range(len(numbers)):
#             first = numbers[i]
#             other = numbers[:i] + numbers[i + 1:]
#             for j in permutation(other):
#                 yield str(first) + j
#
#
# def is_cube(number):
#     number = float(number)
#     if round(number ** (1 / 3), 8) % 1 == 0:
#         return round(number ** (1 / 3), 8)
#     else:
#         return False


# n = 1
# cube = 1
# while True:
#     count = 0
#     cubes = []
#     for per in permutation(list(str(cube))):
#         if per[0] == '0':
#             continue
#         elif is_cube(int(per)) and per not in cubes:
#             cubes.append(per)
#             # print(per, is_cube(int(per)))
#             count += 1
#     print(cube, count, "-------------")
#     if count == 5:
#         break
#     n += 1
#     cube = n ** 3
# print(count)

n = 1
cubes = [1]
while True:
    flag = False
    n += 1
    if len(str(n ** 3)) > len(str(cubes[-1])):
        print(n)
        cube_numbers = [str(x) for x in cubes]
        cube_numbers_digits = [sorted(y) for y in cube_numbers]
        cube_numbers_str = []
        for digits in cube_numbers_digits:
            string = ''
            for digit in digits:
                string += str(digit)
            cube_numbers_str.append(string)
        print(cubes)
        print(cube_numbers_str)
        for string in cube_numbers_str:
            if cube_numbers_str.count(string) == 5:
                flag = True
                print(cubes[cube_numbers_str.index(string)])
                break
        cubes = []
    if flag:
        break
    cubes.append(n ** 3)

