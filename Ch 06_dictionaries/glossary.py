glossary = {
    "function": "a set of instructions that perform a task",
    "method": "a set of instructions that associated with an object",
}

for word in glossary:
    print(f"{word}, {glossary[word]}")

print("\n")

for word in glossary.keys():
    print(f"{word}, {glossary[word]}")