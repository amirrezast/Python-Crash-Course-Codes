from electric_car import Battery, ElectricCar

my_electric_car = ElectricCar("tesla", "three", 2022)
my_electric_car.battery = Battery(100)  # IMPORTANT
print(my_electric_car.get_descriptive_name())
my_electric_car.battery.describe_battery()
my_electric_car.battery.get_range()

tesla = ElectricCar("tesla", "b3", 2020)
tesla.battery = Battery(0)
print(tesla.get_descriptive_name())
tesla.battery.describe_battery()
tesla.battery.get_range()
tesla.battery.upgrade_battery()
tesla.battery.describe_battery()
tesla.battery.get_range()
tesla.fill_gas_tank()
