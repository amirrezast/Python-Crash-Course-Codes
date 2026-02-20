def y(x, n):
    if len(str(x ** n)) == n:
        return True
    else:
        return False


answer = 0
for power in range(1, 22):
    for digits in range(1, 10):
        if y(digits, power):
            print(digits ** power)
            answer += 1
print(':', answer)
