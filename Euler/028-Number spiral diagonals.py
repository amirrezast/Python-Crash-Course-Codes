def spiral_num(n):
    if n == 1:
        return [[1]]
    else:
        new = []
        center = spiral_num(n - 2)
        for i in range(n):
            new.append([])
        current = center[0][-1] + 1
        for i in range(n - 2):
            # generate center rows
            for j in center[i]:
                new[1 + i].append(j)
            new[1 + i].append(current)
            current += 1
        for i in range(n):
            # generate last row
            new[-1].insert(0, current)
            current += 1
        for i in range(n - 2):
            # generate center rows
            new[-i - 2].insert(0, current)
            current += 1
        for i in range(n):
            # generate first row
            new[0].insert(i, current)
            current += 1
        return new


s = 0
index = 0
for z in spiral_num(1001):
    if index == 1000/2:
        s += z[index]
    else:
        s += z[index]
        s += z[-1-index]
    index += 1
print(s)

exit(input("Press ENTER to exit."))
