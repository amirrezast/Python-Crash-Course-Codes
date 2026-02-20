palindrome = []
for number in range(100, 1000):
    for number_1 in range(100, 1000):
        s = number * number_1
        s = str(s)
        s_reversed = s[::-1]
        if s_reversed == s:
            palindrome.append(int(s))
            print(number, number_1, s)

palindrome_sorted = sorted(palindrome)
print(palindrome.index(palindrome_sorted[-1]), palindrome_sorted[-1])

exit(input("Press ENTER to exit."))
