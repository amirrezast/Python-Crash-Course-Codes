import string
import re

with open("E:\PycharmProjects\p042_words.txt") as text:
    words = text.read()
names_a = re.split(r'\W+', words)

names = []
for i in names_a:
    if i:
        names.append(i)

print(names)

value = 1
alphabet = {}
for letter in string.ascii_uppercase:
    alphabet[letter] = value
    value += 1
print(alphabet)


def alphabet_value(let):
    return alphabet[let]


def name_value(name):
    s = 0
    for let in name:
        s += alphabet_value(let)
    return s


count = 0
for name in names:
    if 2 * name_value(name) == int((2 * name_value(name)) ** (1 / 2)) * (int((2 * name_value(name)) ** (1 / 2)) + 1):
        count += 1
print(count)
