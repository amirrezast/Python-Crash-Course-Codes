with open("WIL.txt") as file_object:
    file = file_object.read()
print(file.replace('python', 'C++').rstrip())
with open("WIL.txt") as file_object:
    for line in file_object:
        print(line.rstrip())
with open("WIL.txt") as file_object:
    lines = file_object.readlines()

full_line = ""
for line in lines:
    full_line += line.rstrip()

