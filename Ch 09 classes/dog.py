class Dog:

    """
    a simple attempt to model a dog
    """

    def __init__(self, name, age):
        """
        initialize name and age attributes
        """
        self.name = name
        self.age = age

    def sit(self):
        """
        simulate a dog sitting in response to a command
        """
        print(f"{self.name} is now sitting")

    def roll_over(self):
        """
        simulate a dog rolling over response to a command
        """
        print(f"{self.name.title()} rolled over")


manga_froshian = Dog("Manga Froshian", "1")
print(
    f"every one love {manga_froshian.age}-year old"
    f"{manga_froshian.name}")  # without () at end of name and age

manga_froshian.sit()  # with () at end of
manga_froshian.roll_over()  # with  () at end of

iggy = Dog("iggy", 3)
print(f"\nYour dog name is {iggy.name.title()}, he's {iggy.age}-years old")
iggy.roll_over()
