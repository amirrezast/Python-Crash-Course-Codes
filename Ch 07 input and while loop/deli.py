sandwich_orders = ["pepperoni", "pastrami", "tuna", "pastrami",
                   "beef", "bandary", "pastrami", "hot dog"]
finished_sandwiches = []

print("Deli has run out of 'Pastrami'")
while "pastrami" in sandwich_orders:
    sandwich_orders.remove("pastrami")

while sandwich_orders:
    current_sandwich = sandwich_orders.pop(0)
    finished_sandwiches.append(current_sandwich)
    print(f"I made your {current_sandwich.title()}-sandwich")
