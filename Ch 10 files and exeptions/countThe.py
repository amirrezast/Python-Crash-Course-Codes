filename = input("Count 'the' in file: ")
filename += ".txt"
while True:
    try:
        with open(filename, encoding="utf-8") as file:
            plane_file = file.read()
        the_total = plane_file.count("the")
        the = plane_file.count("the ")
    except FileNotFoundError:
        filename = input(f"{filename} doesn't exist\nCorrect name: ")
        filename += ".txt"
    else:
        print(the_total, the)
        break
