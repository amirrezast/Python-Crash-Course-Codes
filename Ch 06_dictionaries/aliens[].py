
# WRONG # WRONG # WRONG # WRONG # WRONG # WRONG # WRONG # WRONG # WRONG # WRONG # WRONG # WRONG
# alien_0 = {"color": "red", "points": 10, "speed": "fast"}
# alien_1 = {"color": "yellow", "points": 5, "speed": "medium"}
# alien_2 = {"color": "green", "points": 0, "speed": "slow"}
# alienha = [alien_0, alien_1, alien_2] 
# WRONG # WRONG # WRONG # WRONG # WRONG # WRONG # WRONG # WRONG # WRONG # WRONG # WRONG # WRONG

from turtle import color


aliens = []
for n in range(10):
    alien_0 = {"color": "red", "points": 10, "speed": "fast"}
    alien_1 = {"color": "yellow", "points": 5, "speed": "medium"}
    alien_2 = {"color": "green", "points": 0, "speed": "slow"}
    alienha = [alien_0, alien_1, alien_2]
    for alien in alienha:
        aliens.append(alien)
print(len(aliens))

for alien in aliens:
    print(alien)
print(len(aliens))

for alien in aliens:
    if alien["color"] == "green":
        alien["color"] = "yellow"
        alien["points"] = 10
    elif alien["color"] == "yellow":
        alien["color"] = "red"
        alien["points"] = 15
    else:
        alien["color"] = "black"
        alien["points"] = 20
for alien in aliens:
    print(alien)
print(len(aliens))
