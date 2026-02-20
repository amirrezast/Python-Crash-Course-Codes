sum_of_first_100_the_squares = 0
s = 0
for number in range(101):
    sum_of_first_100_the_squares += number**2
    s += number
the_square_of_sum_of_the_first_100 = s**2
print(sum_of_first_100_the_squares)
print(the_square_of_sum_of_the_first_100)

difference = the_square_of_sum_of_the_first_100 - sum_of_first_100_the_squares
print(difference)

input('>')
