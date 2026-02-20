lattice = []
n = int(input('\tnxn lattice\nn: '))
for r in range(n + 1):
    lat = []
    for z in range(n + 1):
        r = str(r)
        z = str(z)
        lat.append(f'{r}{z}')
    lattice.append(lat)
for l in lattice:
    print(l)

x = n
y = n
walk_walk = 0

x_position = 0
y_position = -1

breakpoints = []
for g in range(y):
    breakpoints.append([])
note = []
while x_position < x:
    note.append([])
    while y_position != y:
        y_position += 1
        note[-1].append(lattice[x_position][y_position])

        if x_position == x:
            for gg in range(y_position + 1, y + 1):
                note[-1].append(lattice[x][gg])
            note.append([])
            print(x_position, y_position)
            walk_walk += 1
            if y_position == 0:
                break
            x_position = breakpoints[y_position - 1][-1] + 1
            y_position -= 2
            for aa in range(x_position):
                if aa == 0:
                    for bb in range(y_position + 2):
                        note[-1].append(lattice[aa][bb])
                else:
                    note[-1].append(lattice[aa][bb])

            print('==========')

        elif y_position == y:
            for zz in range(x_position + 1, x + 1):
                note[-1].append(lattice[zz][y])
            note.append([])
            print(x_position, y_position)
            walk_walk += 1
            x_position += 1
            y_position -= 2
            for aa in range(x_position):
                if aa == 0:
                    for bb in range(y_position + 2):
                        note[-1].append(lattice[aa][bb])
                else:
                    note[-1].append(lattice[aa][bb])
            print('-----------')

        else:
            breakpoints[y_position].append(x_position)
            print(x_position, y_position)
    x_position += 1
note.pop()

for nn in note:
    print(nn)
print(walk_walk)
print(len(note))

exit(input("Press ENTER to exit."))

# ['00', '01', '02', '03', '04', '05']
# ['10', '11', '12', '13', '14', '15']
# ['20', '21', '22', '23', '24', '25']
# ['30', '31', '32', '33', '34', '35']
# ['40', '41', '42', '43', '44', '45']
# ['50', '51', '52', '53', '54', '55']
