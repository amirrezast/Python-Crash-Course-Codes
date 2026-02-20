def lattice_way(lattice):
    if len(lattice) == 1 and len(lattice[0]) == 1:
        yield [lattice[-1][-1]]
    else:
        one = [lattice[0][0]]
        i_list = []
        j_list = []
        if len(lattice) > 1:
            for i in lattice[1:]:
                i_list.append(i)
        if len(lattice[0]) > 1:
            for i in range(len(lattice)):
                row = []
                for j in range(1, len(lattice[0])):
                    row.append(lattice[i][j])
                j_list.append(row)
        if len(lattice) > 1:
            for ii in lattice_way(i_list):
                yield one + ii
        if len(lattice[0]) > 1:
            for jj in lattice_way(j_list):
                yield one + jj


lattice = []
n = int(input('\tnxn lattice\nn: '))
for r in range(n + 1):
    lat = []
    for z in range(n + 1):
        r = str(r)
        z = str(z)
        lat.append(f'{r}{z}')
    lattice.append(lat)
print(lattice[:])
index = 0
for a in lattice_way(lattice):
    print(a)
    index += 1
print(index)

exit(input("\nnPress ENTER to exit."))
