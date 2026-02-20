import random


class Restaurant:
    """
    a simple attempt to model a restaurant
    """

    def __init__(self, name, cuisine):
        self.name = name
        self.cuisine = cuisine
        self.number_served = 0

    def describe_restaurant(self):
        print(f"{self.name.title()} is a {self.cuisine.upper()}-restaurant")

    def declare_number_served(self):
        """
        a statement that declare number of served customers
        """
        print(f"{self.name.title()} served {self.number_served}-customers")

    def open_restaurant(self):
        print(f"{self.name.title()} is open now")

    def set_number_served(self, number):
        """
        Set served customer by given number
        """
        if number >= self.number_served:
            self.number_served = number

    def increment_number_served(self, number):
        """
        increment served customer by given number
        """
        if number >= 0:
            self.number_served += number


class IceCreamStand(Restaurant):
    """
    a simple attempt to model an icecream stand
    """

    def __init__(self, name, cuisine="icecream stand"):
        super().__init__(name, cuisine)
        self.flavor = ["strawberry", "chocolate", "coffee", "banana", "nutella", "dark chocolate"]

    def make_triple(self):
        """
        make a three scoop icecream
        """
        t_icecream = []
        for i in range(3):
            t_icecream.append(self.flavor[random.randint(0, 5)])

        print(f"IceCream includes:\n\t{t_icecream}")
