from car import Car

my_car = Car("toyota", "new", 2022)
print(my_car.get_descriptive_name())
my_car.odometer_reading = 100
my_car.read_odometer()
my_car.odometer_updater(10)
my_car.increment_odometer(1000)
my_car.read_odometer()
