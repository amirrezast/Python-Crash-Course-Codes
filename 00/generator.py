import sys

a = [x for x in range(10000)]
print(type(a))
print(sys.getsizeof(a))

b = (z for z in range(10000))
print(type(b))
print(sys.getsizeof(b))

print(next(b))
