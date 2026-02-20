"""A class that can be used to represent an electric car"""
from car import Car


class Battery:
    """
    a simple attempt to model a battery for an electric car
    """

    def __init__(self, battery_size=75):
        self.battery_size = battery_size

    def describe_battery(self):
        """
        Print a statement describing the battery size
        """
        print(f"this car have {self.battery_size}-kwh battery")

    def upgrade_battery(self):
        """
        charge battery
        """
        if self.battery_size != 100:
            print("Battery charged")
            self.battery_size = 100
        else:
            pass

    def get_range(self):
        """
        Print a statement about the range this battery provides
        """
        if self.battery_size == 100:
            rangeh = 315
        elif self.battery_size == 75:
            rangeh = 260

        else:
            rangeh = 0
        print(f"This car can go {rangeh} miles on {self.battery_size}-charge")


class ElectricCar(Car):
    """
    represent aspect of a car, specific to electric vehicles
    """

    def __init__(self, make, model, year):
        """
        Initials attributes of parent class
        """
        super().__init__(make, model, year)
        self.battery = Battery()

    def fill_gas_tank(self):
        """
        Electric cars don't have gas tank
        """
        print("This car doesn't have gas tank")
