import string
import re

with open("E:\PycharmProjects\p022_names.txt") as names:
    nameha = names.read()

names_list = re.split(r'\W+', nameha)
print(names_list)
# remove two '' at beginning and ending of file
names_list.remove('')
names_list.remove('')
names_list.sort()
print(names_list)
print(len(names_list))
print(names_list[937])

value = 1
alphabet_value = {}
for letter in string.ascii_uppercase:
    alphabet_value[letter] = value
    value += 1

sum = 0

ratio = 1
for name in names_list:
    # print(name)
    name_value = 0
    for letter in name:
        # print(alphabet_value[letter])
        name_value += alphabet_value[letter]
    if name == "COLIN":
        print(name)
        print(name_value * ratio)
    # print(name_value)
    # print(name_value*ratio)
    sum += name_value * ratio
    ratio += 1

print(sum)

exit(input("Press ENTER to exit."))
