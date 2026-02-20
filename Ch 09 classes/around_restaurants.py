from restaurant import Restaurant, IceCreamStand

good_mood = Restaurant("hese khob", "fastfood")
good_mood.describe_restaurant()

good_father = Restaurant("pedar khob", "fastfood")
good_father.describe_restaurant()

dozli = Restaurant("dozli", "kababi")
dozli.describe_restaurant()
dozli.declare_number_served()

dozli.set_number_served(100)
dozli.declare_number_served()

dozli.increment_number_served(11)
dozli.declare_number_served()

icepack = IceCreamStand("nemat")
icepack.describe_restaurant()
icepack.make_triple()
