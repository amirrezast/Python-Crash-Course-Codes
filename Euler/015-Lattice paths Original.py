# ['00', '01', '02', '03', '04', '05']
# ['10', '11', '12', '13', '14', '15']
# ['20', '21', '22', '23', '24', '25']
# ['30', '31', '32', '33', '34', '35']
# ['40', '41', '42', '43', '44', '45']
# ['50', '51', '52', '53', '54', '55']
lattice = []
n = int(input('\tnxn lattice\nn: '))
for r in range(n + 1):
    lat = []
    for z in range(n + 1):
        r = str(r)
        z = str(z)
        lat.append(f'{r}{z}')
    lattice.append(lat)

x = n
y = n
x_position = 2
y_position = 2

print('====')
ways = lattice[:][:]
ways.reverse()

for l in ways:
    l.reverse()

ways[0][0] = 0
ways[0][1] = 1
ways[1][0] = 1
ways[1][1] = 2

while x_position and y_position < n + 1:
    for a in range(x_position):
        if a - 1 < 0:
            ways[a][y_position] = ways[a][y_position - 1]
        else:
            ways[a][y_position] = ways[a][y_position - 1] + ways[a - 1][y_position]
    for b in range(y_position):
        if b - 1 < 0:
            ways[y_position][b] = ways[y_position - 1][b]
        else:
            ways[y_position][b] = ways[y_position - 1][b] + ways[y_position][b - 1]
    ways[x_position][y_position] = int(ways[x_position - 1][y_position]) + int(ways[x_position][y_position - 1])
    x_position += 1
    y_position += 1

print(ways[n][n])

exit(input('Press ENTER to exit'))