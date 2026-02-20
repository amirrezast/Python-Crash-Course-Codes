def d(n):
	s = 0
	for i in range(1, (int(n/2))+1):
		if n % i == 0:
			s += i
	return s

amicable_numbers = []
for number in range(10000+1):
	a = d(number)
	b = d(a)
	if b == number and number != a :
		if number not in amicable_numbers: 
			print(number,a)
		amicable_numbers.append(number)
		amicable_numbers.append(a)

print(sum(set(amicable_numbers)))

exit(input("Press ENTER to exit."))
