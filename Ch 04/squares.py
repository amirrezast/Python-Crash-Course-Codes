squares = []
for number in range(1, 11):
    square = number ** 2
    squares.append(square)
print(f"First ten squares number: {squares}")

cubes = []
for number in range(1, 10):
    cubes.append(number**3)
print(f"First ten cubes number: {cubes}\n")

print(min(cubes))
print(max(cubes))
print(sum(cubes))

