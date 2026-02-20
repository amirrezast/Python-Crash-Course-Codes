# h + n/d

def down(h, u, d):
    new_h = h * d
    new_d = u + new_h
    return new_d


def up(d):
    return d


def sum_hds(h, u, d, x):
    if x != 0:
        new_x = x - 1
        new_u = up(d)
        new_d = down(h, u, d)
        original = [f"{new_u + new_d}/{new_d}", new_u + new_d, new_d]
        yield [new_u, new_d, original]
        for s in sum_hds(h, new_u, new_d, new_x):
            yield s


# def sum_hds(h, u, d, x):
#     if x != 0:
#         new_x = x - 1
#         new_u = up(d)
#         new_d = down(h, u, d)
#         original = [f"{new_u + new_d}/{new_d}", new_u + new_d, new_d]
#         yield [new_u, new_d, original]
#         for s in sum_hds(h, new_u, new_d, new_x):
#             yield s


def digits_count(num):
    return len(str(num))


answer = 0
z = 1
for a in sum_hds(2, 1, 2, 500):
    z += 1
    if digits_count(a[-1][-2]) > digits_count(a[-1][-1]):
        answer += 1
    if z == 501:
        c = a

for a in sum_hds(2, c[0], c[1], 499):
    if digits_count(a[-1][-2]) > digits_count(a[-1][-1]):
        answer += 1
    z += 1
print(z)
print(answer)
