###################
number_list = []
for i in range(2, 1000):
    number_list.append(str(float("{:.18f}".format(1 / i))))
number_list_extend = []
for i in number_list:
    x = []
    for z in i[2:]:
        x.append(z)
    number_list_extend.append(x)
zz = []
xx = []
length = []
index = 2
for number in number_list_extend:
    flag = True
    for i in range(0, 9):
        for j in range(i + 1, 9):
            # if number[i:j + 1] == [0, 0]:
            #     flag = False
            #     if not flag:
            #         break
            if number[j + 1:j + (j - i) + 2]:
                if number[i:j + 1] == number[j + 1:j + (j - i) + 2]:
                    print(index)
                    print(number)
                    print(number[j + 1:j + (j - i) + 2])
                    xx.append(index)
                    length.append(len(number[i:j + 1]))
                    # if length[-1] == 8:
                    #     zz.append(number)
                    #     xx.append(index)
                    # print(f"index = {index}")
                    flag = False
                    if not flag:
                        break
                if not flag:
                    break
            if not flag:
                break
        if not flag:
            break
    index += 1
# length.sort()
# print(number_list_extend[983])
# print(length[-1])
print(xx)
# print(zz)
# for i in number_list:
#     print(i)
# print(len(str(3333333333333333)))

exit(input("Press ENTER to exit."))
