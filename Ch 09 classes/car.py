"""A class that can be used to represent a car"""


class Car:
    """
    a simple attempt to represent a car
    """

    def __init__(self, make, model, year):
        """
        :param make: company that make the car
        :param model: model
        :param year: manufacturing year
        """
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def fill_gas_tank(self):
        print("Fill gas tank")

    def get_descriptive_name(self):
        """
        Return a neatly formatted name
        """
        long_name = f"{self.year} {self.make.title()} {self.model.title()}"
        return long_name

    def read_odometer(self):
        """
        print a statement showing the car's mileage
        """
        print(f"This car has {self.odometer_reading} miles on it")

    def odometer_updater(self, mileage):
        """
        set the odometer to given value
        reject tries to roll the odometer back
        """
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print(f"You can't roll the odometer back")

    def increment_odometer(self, add_mile):
        """
        increase mileage by given add_mile
        """
        if add_mile >= 0:
            self.odometer_reading += add_mile
