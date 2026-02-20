import random

num_let = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0, "a", "b", "c", "d", "x"]

winner_ticket = ""
for n in range(4):
    pop_index = num_let.pop(random.randint(0, len(num_let) - 1))
    winner_ticket += str(pop_index)

print(f"WINNER: {winner_ticket.upper()}")

# my_ticket = "3X6D"
# gamble_counter = 0
# while True:
#     num_let = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0, "a", "b", "c", "d", "x"]
#     gamble_counter += 1
#     print(gamble_counter)
#     winner_ticket = ""
#     for n in range(4):
#         pop_index = num_let.pop(random.randint(0, len(num_let) - 1))
#         winner_ticket += str(pop_index)
#     print(winner_ticket.upper())
#     if winner_ticket == my_ticket.upper():
#         print(f"You WIN: {my_ticket}")
#         break
