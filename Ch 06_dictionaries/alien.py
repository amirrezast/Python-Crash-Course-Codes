alien_0 = {"color": "green", "points": 5, "speed": "fast"}
print(alien_0)

del alien_0["points"]
print(alien_0)

points = alien_0.get("points", "no point value asssigned")
print(points)

