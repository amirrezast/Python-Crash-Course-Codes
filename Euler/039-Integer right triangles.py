def is_right_angle(a, b, c):
    if c ** 2 == a ** 2 + b ** 2 and a + b > c:
        return True
    else:
        return False


triangle_list = []
for number in range(1, 1001):
    n = 1
    print(number)
    for a in range(1, number + 1):
        if a == number - 1:
            break
        for b in range(a, number + 1):
            c = number - (a + b)
            if c <= b or c <= a:
                break
            if a + b < c:
                continue
            if is_right_angle(a, b, c):
                triangle_list.append([a, b, c, n, number])
                n += 1

p_list = []
for x in triangle_list:
    p_list.append([x[-2]])
    p_list[-1].append(x[-1])
p_list.sort()
print(p_list[-1][-1])
