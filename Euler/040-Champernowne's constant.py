number = "0"
num = 1
while True:
    if len(number) > 1_000_000:
        break
    number += str(num)
    num += 1
print(number[100])

print(int(number[1]) * int(number[10]) * int(number[100]) * int(number[1000]) * int(number[10000]) * int(
    number[100000]) * int(number[1000000]))
