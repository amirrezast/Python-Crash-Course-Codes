def is_pandigital(number, digits):
    flag = True
    for d in range(1, digits + 1):
        if str(number).count(str(d)) != 1:
            flag = False
            break
    if flag:
        return True
    else:
        return False


def unusual_pandigital(digits):
    multi_dn = int(digits / 2)  # multiplier min digits number
    for k in range(1, int(multi_dn)):
        for i in range(10 ** k, 10 ** (k + 1)):
            for j in range(10 ** (multi_dn - k - 1), 10 ** (multi_dn - k)):
                product = i * j
                digit_ha = str(i) + str(j) + str(product)
                if len(digit_ha) > digits:
                    break
                if len(digit_ha) == digits:
                    digit_ha = int(digit_ha)
                    if is_pandigital(digit_ha, digits):
                        yield [i, j, product]


unusual = []
for a in unusual_pandigital(9):
    unusual.append(a[-1])
    print(a)

unusual.sort()
for a in set(unusual):
    print(a)

print(sum(set(unusual)))

exit(input("Press ENTER to exit."))
