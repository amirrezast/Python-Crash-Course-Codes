with open("pi_digits.txt") as file_object:
    contents = file_object.read()
contents = contents.rstrip()
print(contents)

with open("pi_digits.txt") as file_object:
    for line in file_object:
        print(line.rstrip())
with open("pi_digits.txt") as file_object:
    contents2 = file_object.readlines()
print(contents2)
for line in contents2:
    print(line.rstrip())
pi = ""
for line in contents2:
    pi += line.rstrip()
pi_original = ""
for line in contents2:
    pi_original += line.strip()
print(pi)
print(pi_original)
with open("pi_million_digits.txt") as file_object_2:
    contents_list = file_object_2.readlines()
pi_million = ""
for line in contents_list:
    pi_million += line.strip()
birth_day = input("BirthDay mmddyy: ")
if birth_day in pi_million:
    print("Your BirthDay appears in first million digits of Pi")
else:
    print("Your BirthDay dose not appears in first million digits of Pi")
