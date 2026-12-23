"""6.2.6 — Membership checks whether a key exists in the dictionary."""
cubes = {1: 1, 2: 8, 3: 27, 4: 64, 5: 125, 6: 216}
print("3 in cubes:", 3 in cubes)
print("7 not in cubes:", 7 not in cubes)
print("10 in cubes:", 10 in cubes)
print("'27' in cubes:", "27" in cubes)  # Values are not searched by in.
