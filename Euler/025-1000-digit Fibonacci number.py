fib = [1, 1]
index = 3
while True:
    fib.append(fib[-1] + fib[-2])
    if len(str(fib[-1])) >= 1000:
        print(index)
        break
    index += 1

exit(input("Press ENTER to exit."))
