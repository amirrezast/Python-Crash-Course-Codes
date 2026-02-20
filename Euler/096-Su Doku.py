# def sudoku_dimensions(file_location):
#     with open(file_location) as file:
#         sudoku_files = file.read()
#
#     su_dokus_inline = sudoku_files.split("\n")
#     for line in su_dokus_inline:
#         if line[0] == "G":
#             su_dokus_inline.remove(line)
#     su_dokus_nine_line = []
#     sudoku = []
#     for line in su_dokus_inline:
#         sudoku.append(line)
#         if len(sudoku) == 9:
#             su_dokus_nine_line.append(sudoku)
#             sudoku = []
#     sudokus = []
#     for sudoku_liner in su_dokus_nine_line:
#         sudoku = []
#         for row in range(0, 3):
#             row_sudoku = []
#             for column in range(0, 3):
#                 square = []
#                 for row_of_three in range(3 * row, 3 * row + 3):
#                     row_square = []
#                     for column_of_three in range(3 * column, 3 * column + 3):
#                         row_square.append(int(sudoku_liner[row_of_three][column_of_three]))
#                     square.append(row_square)
#                 row_sudoku.append(square)
#             sudoku.append(row_sudoku)
#         sudokus.append(sudoku)
#     return sudokus
######]\
from Euler_Functions import choose
import time


def common_elements(list1, list2):
    return [element for element in list1 if element in list2]


def common_elements_quad(list1, list2, list3, list4):
    list_c1 = [element for element in list1 if element in list2]
    list_c2 = [element for element in list3 if element in list_c1]
    return [element for element in list4 if element in list_c2]


def sudokus_2d(file_location):
    with open(file_location) as file:
        sudoku_files = file.read()

    su_dokus_inline = sudoku_files.split("\n")
    for line in su_dokus_inline:
        if line[0] == "G":
            su_dokus_inline.remove(line)
    su_dokus_nine_line = []
    sudoku = []
    for line in su_dokus_inline:
        sudoku.append(line)
        if len(sudoku) == 9:
            su_dokus_nine_line.append(sudoku)
            sudoku = []
    sudokus = []
    for sudoku_liner in su_dokus_nine_line:
        sudoku = []
        for line in sudoku_liner:
            sudoku_row = []
            for n in line:
                sudoku_row.append(int(n))
            sudoku.append(sudoku_row)
        sudokus.append(sudoku)
    return sudokus


def square_maker(x, y, sudoku_2dimensional):
    square = []
    for row in range(3 * (x // 3), 3 * (x // 3 + 1)):
        for column in range(3 * (y // 3), 3 * (y // 3 + 1)):
            if sudoku_2dimensional[row][column] != 0:
                square.append(sudoku_2dimensional[row][column])
    return square


def possibility_check(x, y, sudoku_2dimensional):
    possibilities = []
    square = square_maker(x, y, sudoku_2dimensional)
    for number in range(1, 10):
        flag = True
        if number in square:
            flag = False
            continue
        for n_rc in range(9):
            if number == sudoku_2dimensional[x][n_rc]:
                flag = False
                break
            if number == sudoku_2dimensional[n_rc][y]:
                flag = False
                break
        if flag:
            possibilities.append(number)
    return possibilities


def possibility_remover_r(possible, x, sudoku_2dimensional):
    for column in range(9):
        if type(sudoku_2dimensional[x][column]) == list and possible in sudoku_2dimensional[x][column]:
            sudoku_2dimensional[x][column].remove(possible)


def possibility_remover_c(possible, y, sudoku_2dimensional):
    for row in range(9):
        if type(sudoku_2dimensional[row][y]) == list and possible in sudoku_2dimensional[row][y]:
            sudoku_2dimensional[row][y].remove(possible)


def possibility_remover_s(possible, x, y, sudoku_2dimensional):
    for row in range(3 * (x // 3), 3 * (x // 3 + 1)):
        for column in range(3 * (y // 3), 3 * (y // 3 + 1)):
            if type(sudoku_2dimensional[row][column]) == list and possible in sudoku_2dimensional[row][column]:
                sudoku_2dimensional[row][column].remove(possible)


def only_possibility(x, y, sudoku_2dimensional, possibilities):
    if len(possibilities) == 1:
        possible = possibilities[0]
        sudoku_2dimensional[x][y] = possible
        possibility_remover_r(possible, x, sudoku_2dimensional)
        possibility_remover_c(possible, y, sudoku_2dimensional)
        possibility_remover_s(possible, x, y, sudoku_2dimensional)
        return True


def only_one_in_r(x, y, sudoku_2dimensional, possibilities):
    for possible in possibilities:
        flag = True
        for n_c in range(9):
            if n_c == y:
                continue
            if type(sudoku_2dimensional[x][n_c]) == list and possible in \
                    sudoku_2dimensional[x][n_c]:
                flag = False
                break
        if flag:
            sudoku_2dimensional[x][y] = possible
            possibility_remover_c(possible, y, sudoku_2dimensional)
            possibility_remover_s(possible, x, y, sudoku_2dimensional)
            return True


def only_one_in_c(x, y, sudoku_2dimensional, possibilities):
    for possible in possibilities:
        flag = True
        for n_r in range(9):
            if n_r == x:
                continue
            if type(sudoku_2dimensional[x][n_r]) == list and possible in \
                    sudoku_2dimensional[x][n_r]:
                flag = False
                break
        if flag:
            sudoku_2dimensional[x][y] = possible
            possibility_remover_r(possible, x, sudoku_2dimensional)
            possibility_remover_s(possible, x, y, sudoku_2dimensional)
            return True


def only_one_in_s(x, y, sudoku_2dimensional, possibilities):
    for possible in possibilities:
        flag = True
        for n_sr in range(3 * (x // 3), 3 * (x // 3 + 1)):
            for n_sc in range(3 * (y // 3), 3 * (y // 3 + 1)):
                if n_sr == x and n_sc == y:
                    continue
                if type(sudoku_2dimensional[n_sr][n_sc]) == list and possible in \
                        sudoku_2dimensional[n_sr][n_sc]:
                    flag = False
                    break
            if not flag:
                break
        if flag:
            sudoku_2dimensional[x][y] = possible
            possibility_remover_r(possible, x, sudoku_2dimensional)
            possibility_remover_c(possible, y, sudoku_2dimensional)
            return True


def oo_in_row_s(x, y, sudoku_2dimensional, possibilities):
    for possible in possibilities:
        flag = True
        for n_sr in range(3 * (x // 3), 3 * (x // 3 + 1)):
            if n_sr == x:
                continue
            for n_sc in range(3 * (y // 3), 3 * (y // 3 + 1)):
                if type(sudoku_2dimensional[n_sr][n_sc]) == list and possible in \
                        sudoku_2dimensional[n_sr][n_sc]:
                    flag = False
                    break
            if not flag:
                break
        if flag:
            n_c = [n_sc for n_sc in range(3 * (y // 3), 3 * (y // 3 + 1))]
            for column in range(9):
                if column in n_c:
                    continue
                if type(sudoku_2dimensional[x][column]) == list and possible in sudoku_2dimensional[x][column]:
                    sudoku_2dimensional[x][column].remove(possible)
            return True


def oo_in_row(x, y, sudoku_2dimensional, possibilities):
    for possible in possibilities:
        flag = True
        n_sc_list = [n_sc for n_sc in range(3 * (y // 3), 3 * (y // 3 + 1))]
        for n_c in range(9):
            if n_c in n_sc_list:
                continue
            if type(sudoku_2dimensional[x][n_c]) == list and possible in sudoku_2dimensional[x][n_c]:
                flag = False
                break
        if flag:
            for row in range(3 * (x // 3), 3 * (x // 3 + 1)):
                if row == x:
                    continue
                for column in range(3 * (y // 3), 3 * (y // 3 + 1)):
                    if type(sudoku_2dimensional[row][column]) == list and possible in sudoku_2dimensional[row][column]:
                        sudoku_2dimensional[row][column].remove(possible)
            return True


def oo_in_column_s(x, y, sudoku_2dimensional, possibilities):
    for possible in possibilities:
        flag = True
        for n_sc in range(3 * (y // 3), 3 * (y // 3 + 1)):
            if n_sc == y:
                continue
            for n_sr in range(3 * (x // 3), 3 * (x // 3 + 1)):
                if type(sudoku_2dimensional[n_sr][n_sc]) == list and possible in \
                        sudoku_2dimensional[n_sr][n_sc]:
                    flag = False
                    break
            if not flag:
                break
        if flag:
            n_r = [n_rc for n_rc in range(3 * (x // 3), 3 * (x // 3 + 1))]
            for row in range(9):
                if row in n_r:
                    continue
                if type(sudoku_2dimensional[row][y]) == list and possible in sudoku_2dimensional[row][y]:
                    sudoku_2dimensional[row][y].remove(possible)
            return True


def oo_in_column(x, y, sudoku_2dimensional, possibilities):
    for possible in possibilities:
        flag = True
        n_sr_list = [n_sr for n_sr in range(3 * (x // 3), 3 * (x // 3 + 1))]
        for n_r in range(9):
            if n_r in n_sr_list:
                continue
            if type(sudoku_2dimensional[n_r][y]) == list and possible in sudoku_2dimensional[n_r][y]:
                flag = False
                break
        if flag:
            for column in range(3 * (y // 3), 3 * (y // 3 + 1)):
                if column == y:
                    continue
                for row in range(3 * (x // 3), 3 * (x // 3 + 1)):
                    if type(sudoku_2dimensional[row][column]) == list and possible in sudoku_2dimensional[row][column]:
                        sudoku_2dimensional[row][column].remove(possible)
            return True


def naked_pair_of_two(x, y, sudoku_2dimensional, possibilities):
    if len(possibilities) == 2:

        for column in range(9):
            if column == y:
                continue
            if type(sudoku_2dimensional[x][column]) == list and sudoku_2dimensional[x][column] == \
                    sudoku_2dimensional[x][y]:
                flag = False
                for c in range(9):
                    if c == y:
                        continue
                    if c == column:
                        continue
                    if type(sudoku_2dimensional[x][c]) == list and possibilities[0] in sudoku_2dimensional[x][c]:
                        sudoku_2dimensional[x][c].remove(possibilities[0])
                        flag = True
                    if type(sudoku_2dimensional[x][c]) == list and possibilities[1] in sudoku_2dimensional[x][c]:
                        sudoku_2dimensional[x][c].remove(possibilities[1])
                return True

        for row in range(9):
            if row == x:
                continue
            if type(sudoku_2dimensional[row][y]) == list and sudoku_2dimensional[row][y] == sudoku_2dimensional[x][y]:
                for r in range(9):
                    if r == x:
                        continue
                    if r == row:
                        continue
                    if type(sudoku_2dimensional[r][y]) == list and possibilities[0] in sudoku_2dimensional[r][y]:
                        sudoku_2dimensional[r][y].remove(possibilities[0])
                    if type(sudoku_2dimensional[r][y]) == list and possibilities[1] in sudoku_2dimensional[r][y]:
                        sudoku_2dimensional[r][y].remove(possibilities[1])
                return True

        for row in range(3 * (x // 3), 3 * (x // 3 + 1)):
            for column in range(3 * (y // 3), 3 * (y // 3 + 1)):
                if row == x and column == y:
                    continue
                if type(sudoku_2dimensional[row][column]) == list and sudoku_2dimensional[row][column] == \
                        sudoku_2dimensional[x][y]:
                    for r in range(3 * (x // 3), 3 * (x // 3 + 1)):
                        for c in range(3 * (y // 3), 3 * (y // 3 + 1)):
                            if r == row and c == column:
                                continue
                            if r == x and c == y:
                                continue
                            if type(sudoku_2dimensional[r][c]) == list \
                                    and possibilities[0] in sudoku_2dimensional[r][c]:
                                sudoku_2dimensional[r][c].remove(possibilities[0])
                            if type(sudoku_2dimensional[r][c]) == list \
                                    and possibilities[1] in sudoku_2dimensional[r][c]:
                                sudoku_2dimensional[r][c].remove(possibilities[1])
                    return True


def hidden_pair_of_two(x, y, sudoku_2dimensional, possibilities):
    for column in range(9):
        if column == y:
            continue
        if type(sudoku_2dimensional[x][column]) == list:
            if len(sudoku_2dimensional[x][column]) > 2 or len(possibilities) > 2:
                common = common_elements(possibilities, sudoku_2dimensional[x][column])
                hidden_pairs = []
                if len(common) >= 2:
                    for pair in choose(common, 2):
                        flag = True
                        for p in pair:
                            for c in range(9):
                                if c == y or c == column:
                                    continue
                                if type(sudoku_2dimensional[x][c]) == list and p in sudoku_2dimensional[x][c]:
                                    flag = False
                                    break
                            if not flag:
                                break
                        if flag:
                            for p in pair:
                                hidden_pairs.append(p)
                        if len(hidden_pairs) >= 2:
                            break
                    if len(hidden_pairs) == 2:
                        sudoku_2dimensional[x][y] = hidden_pairs[:]
                        sudoku_2dimensional[x][column] = hidden_pairs[:]
                        return True

    for row in range(9):
        if row == x:
            continue
        if type(sudoku_2dimensional[row][y]) == list:
            if len(sudoku_2dimensional[row][y]) > 2 or len(possibilities) > 2:
                common = common_elements(possibilities, sudoku_2dimensional[row][y])
                hidden_pairs = []
                if len(common) >= 2:
                    for pair in choose(common, 2):
                        flag = True
                        for p in pair:
                            for r in range(9):
                                if r == x or r == row:
                                    continue
                                if type(sudoku_2dimensional[r][y]) == list and p in sudoku_2dimensional[r][y]:
                                    flag = False
                                    break
                            if not flag:
                                break
                        if flag:
                            for p in pair:
                                hidden_pairs.append(p)
                        if len(hidden_pairs) >= 2:
                            break
                    if len(hidden_pairs) == 2:
                        sudoku_2dimensional[x][y] = hidden_pairs[:]
                        sudoku_2dimensional[row][y] = hidden_pairs[:]
                        return True

    for row in range(3 * (x // 3), 3 * (x // 3 + 1)):
        for column in range(3 * (y // 3), 3 * (y // 3 + 1)):
            if row == x and column == y:
                continue
            if type(sudoku_2dimensional[row][column]) == list:
                if len(sudoku_2dimensional[row][column]) > 2 or len(possibilities) > 2:
                    common = common_elements(possibilities, sudoku_2dimensional[row][column])
                    hidden_pairs = []
                    if len(common) >= 2:
                        for pair in choose(common, 2):
                            flag = True
                            for p in pair:
                                for r in range(9):
                                    for c in range(9):
                                        if r == x and c == y:
                                            continue
                                        if r == row and c == column:
                                            continue
                                        if type(sudoku_2dimensional[r][c]) == list and p in sudoku_2dimensional[r][c]:
                                            flag = False
                                            break
                                    if not flag:
                                        break
                                if not flag:
                                    break
                            if flag:
                                for p in pair:
                                    hidden_pairs.append(p)
                            if len(hidden_pairs) >= 2:
                                break
                        if len(hidden_pairs) == 2:
                            sudoku_2dimensional[x][y] = hidden_pairs[:]
                            sudoku_2dimensional[row][column] = hidden_pairs[:]
                            return True


def check_only_two_row(a, b, x, sudoku_2dimensional, possible):
    flag = True
    for cs in range(9):
        if cs == a or cs == b:
            continue
        if type(sudoku_2dimensional[x][cs]) == list and possible in sudoku_2dimensional[x][cs]:
            flag = False
            break
    return flag


def check_only_two_column(a, b, y, sudoku_2dimensional, possible):
    flag = True
    for r in range(9):
        if r == a or r == b:
            continue
        if type(sudoku_2dimensional[r][y]) == list and possible in sudoku_2dimensional[r][y]:
            flag = False
            break
    return flag


def x_wings_row(sudoku_2dimensional):
    for row in range(7):
        for r in range(row + 2, 9):
            for column in range(8):
                for c in range(column + 1, 9):
                    if type(sudoku_2dimensional[row][column]) != list:
                        continue
                    if type(sudoku_2dimensional[row][c]) != list:
                        continue
                    if type(sudoku_2dimensional[r][column]) != list:
                        continue
                    if type(sudoku_2dimensional[r][c]) != list:
                        continue
                    if len(common_elements_quad(sudoku_2dimensional[row][column], sudoku_2dimensional[row][c],
                                                sudoku_2dimensional[r][column], sudoku_2dimensional[r][c])) == 0:
                        continue
                    for possible in common_elements_quad(sudoku_2dimensional[row][column], sudoku_2dimensional[row][c],
                                                         sudoku_2dimensional[r][column], sudoku_2dimensional[r][c]):
                        if check_only_two_row(column, c, row, sudoku_2dimensional, possible) and check_only_two_row(
                                column, c, r, sudoku_2dimensional, possible):
                            for other_row in range(9):
                                if other_row == row or other_row == r:
                                    continue
                                if type(sudoku_2dimensional[other_row][column]) == list and possible in \
                                        sudoku_2dimensional[other_row][column]:
                                    sudoku_2dimensional[other_row][column].remove(possible)
                                if type(sudoku_2dimensional[other_row][c]) == list and possible in \
                                        sudoku_2dimensional[other_row][c]:
                                    sudoku_2dimensional[other_row][c].remove(possible)


def x_wings_column(sudoku_2dimensional):
    for column in range(7):
        for c in range(column + 2, 9):
            for row in range(8):
                for r in range(row + 1, 9):
                    if type(sudoku_2dimensional[row][column]) != list:
                        continue
                    if type(sudoku_2dimensional[row][c]) != list:
                        continue
                    if type(sudoku_2dimensional[r][column]) != list:
                        continue
                    if type(sudoku_2dimensional[r][c]) != list:
                        continue
                    if len(common_elements_quad(sudoku_2dimensional[row][column], sudoku_2dimensional[row][c],
                                                sudoku_2dimensional[r][column], sudoku_2dimensional[r][c])) == 0:
                        continue
                    for possible in common_elements_quad(sudoku_2dimensional[row][column], sudoku_2dimensional[row][c],
                                                         sudoku_2dimensional[r][column], sudoku_2dimensional[r][c]):
                        if check_only_two_column(row, r, column, sudoku_2dimensional,
                                                 possible) and check_only_two_column(row, r, c, sudoku_2dimensional,
                                                                                     possible):
                            for other_column in range(9):
                                if other_column == column or other_column == c:
                                    continue
                                if type(sudoku_2dimensional[row][other_column]) == list and possible in \
                                        sudoku_2dimensional[row][other_column]:
                                    sudoku_2dimensional[row][other_column].remove(possible)
                                if type(sudoku_2dimensional[r][other_column]) == list and possible in \
                                        sudoku_2dimensional[r][other_column]:
                                    sudoku_2dimensional[r][other_column].remove(possible)


def sudoku_solver(sudoku_2d):
    for x in range(9):
        for y in range(9):
            if sudoku_2d[x][y] == 0:
                sudoku_2d[x][y] = possibility_check(x, y, sudoku_2d)

    time1 = time.time()
    while True:
        flag0 = True
        for x in range(9):
            for y in range(9):
                if type(sudoku_2d[x][y]) == list:
                    flag0 = False
                if type(sudoku_2d[x][y]) != list:
                    continue
                possibilities = sudoku_2d[x][y]
                if only_possibility(x, y, sudoku_2d, possibilities):
                    break
                if only_one_in_r(x, y, sudoku_2d, possibilities):
                    break
                if only_one_in_c(x, y, sudoku_2d, possibilities):
                    break
                if only_one_in_s(x, y, sudoku_2d, possibilities):
                    break
                oo_in_row_s(x, y, sudoku_2d, possibilities)
                oo_in_column_s(x, y, sudoku_2d, possibilities)
                oo_in_row(x, y, sudoku_2d, possibilities)
                oo_in_column(x, y, sudoku_2d, possibilities)
                naked_pair_of_two(x, y, sudoku_2d, possibilities)
                hidden_pair_of_two(x, y, sudoku_2d, possibilities)
        time2 = time.time()
        if time2 - time1 > 0.03:
            x_wings_row(sudoku_2d)
            x_wings_column(sudoku_2d)
        # for w in sudoku_2d:
        #     print(w)
        # print('----------')
        # if flag0:
        #     break

        if time2 - time1 > 2:
            print("XXXXXXXXXXXX")
            break
        if flag0:
            print(time2 - time1)
            break


sudokus_2dimensional = sudokus_2d('files/p096_sudoku.txt')
sudoku = sudokus_2dimensional[:]

# sudoku_solver(sudoku)
# for row in sudoku:
#     print(row)

n = 1
add = 0
for s in sudoku:
    print(n)
    sudoku_solver(s)
    x = s[0][:3]
    num = 0
    for m in range(3):
        num += x[m] * (10 ** (2 - m))
    add += num
    for row in s:
        print(row)
    n += 1
    print("-------------")
print(add)

input('...')