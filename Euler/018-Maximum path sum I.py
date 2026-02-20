a = '''75
95 64
17 47 82
18 35 87 10
20 04 82 47 65
19 01 23 75 03 34
88 02 77 73 07 63 67
99 65 04 28 06 16 70 92
41 41 26 56 83 40 80 70 33
41 48 72 33 47 32 37 16 94 29
53 71 44 65 25 43 91 52 97 51 14
70 11 33 28 77 73 17 78 39 68 17 57
91 71 52 38 17 14 91 43 58 50 27 29 48
63 66 04 68 89 53 67 30 73 16 69 87 40 31
04 62 98 27 23 09 70 98 73 93 38 53 60 04 23'''
b = a.split("\n")
c = []
for x in b:
    c.append([])
    c[-1] = x.split(' ')
    for y in range(len(c[-1])):
        if (c[-1][y])[0] == "0":
            c[-1][y] = (c[-1][y])[1:]
        c[-1][y] = int(c[-1][y])


for x in c:
    print(x)

x = len(c)
y = len(c[-1])

x_position = 0
ways = [[c[0][0]]]

while x_position != x-1:
    ways_extra1 = []
    ways_extra2 = []
    ways_copy = []
    for way in ways:
        ways_extra1 = way[:]
        ways_extra2 = way[:]
        y_position = c[x_position].index(way[-1])
        ways_extra1.append(c[x_position + 1][y_position])
        ways_extra2.append(c[x_position + 1][y_position + 1])
        ways_copy.append(ways_extra1)
        ways_copy.append(ways_extra2)
        y_position += 1

    ways = ways_copy[:]
    x_position += 1


for way in ways:
    print(way)
print(len(ways))
ways_sum = [sum(way) for way in ways]
ways_sum.sort()
print(ways_sum[-1])

exit(input("Press ENTER to exit."))
