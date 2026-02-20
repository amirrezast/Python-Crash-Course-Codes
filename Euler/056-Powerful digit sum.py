def power(aa, bb):
    return aa ** bb


def digits_sum(number):
    number_copy = str(number)
    s = 0
    for d in number_copy:
        s += int(d)
    return s


max_digital_sum = 0
for a in range(1, 100):
    for b in range(1, 100):
        if digits_sum(power(a, b)) > max_digital_sum:
            max_digital_sum = digits_sum((power(a, b)))

print(max_digital_sum)
