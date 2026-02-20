while True:
    name = input("Name: ")
    if name == "end":
        break
    reason = input("Python reasons why: ")
    with open("why Python.txt", 'a') as pyreason:
        pyreason.write(f"{name.title()} like Python because: {reason}\n")
