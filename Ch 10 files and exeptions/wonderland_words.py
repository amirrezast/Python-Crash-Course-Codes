def count_words(filename):
    """Count approximate number of words in a file"""
    while True:
        try:
            with open(filename, encoding="utf-8") as file:
                content = file.read()
        except FileNotFoundError:
            # or pass
            filename = input(f"{filename} doesn't exist\nCorrect name: ")
            filename += ".txt"
        else:
            words = content.split()
            print(f"{filename}:    {len(words)}-words")
            break


library = ["Sketches in Egypt by Charles Dana Gibson", "alice in wonderland", "Nappy has a new friend by Inez Hogan"]
for doc in library:
    doc += ".txt"
    count_words(doc)
