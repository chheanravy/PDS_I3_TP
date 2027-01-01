"""6.2.7 Built-In Dictionary Functions — all(), any(), len(), sorted(), str()."""
cubes = {1: 1, 2: 8, 3: 27, 4: 64, 5: 125, 6: 216}
print("all(cubes):", all(cubes))
print("any(cubes):", any(cubes))
print("len(cubes):", len(cubes))
print("sorted keys:", sorted(cubes))
print("String representation:", str(cubes))

empty = {}
print("all(empty):", all(empty))
print("any(empty):", any(empty))
