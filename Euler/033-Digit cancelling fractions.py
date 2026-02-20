for i in range(9, 100):
    for j in range(9, 100):
        i_j_str = []
        for a in str(i):
            if a == "0":
                break
            for b in str(j):
                if a == "0":
                    break
                if a == b:
                    i_j_str.append([str(i).strip(a), str(j).strip(b)])
                    if i_j_str[-1][0] == "":
                        i_j_str[-1][0] += a
                    if i_j_str[-1][-1] == "":
                        i_j_str[-1][-1] += b

        for k in i_j_str:
            try:
                if int(k[0]) / int(k[-1]) == i / j and i / j < 1:
                    print(i, j)
            except ZeroDivisionError:
                continue
