motorcycles = ['honda', 'yamaha', 'honda',  'suzuki']
print(motorcycles)
motorcycles.append("ducati")
print(motorcycles)
motorcycles.insert(1, "tehran2nd")
print(motorcycles)
del motorcycles[1]
print(motorcycles)

popped_motorcycle = motorcycles.pop()  #
print(popped_motorcycle)               # = print motorcycles.pop()

print(motorcycles)

popped_motorcycle_2 = motorcycles.pop(1)
print(f"I missed my 2nd motorcycle {popped_motorcycle_2.title()} and now i just have tow motorcycle({motorcycles})")

too_expensive = motorcycles[0]
motorcycles.remove("honda")
print(too_expensive)
print(motorcycles)
