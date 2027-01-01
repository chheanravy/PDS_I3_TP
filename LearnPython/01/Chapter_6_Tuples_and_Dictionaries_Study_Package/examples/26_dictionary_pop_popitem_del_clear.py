"""6.2.4 Deleting Elements — pop(), popitem(), del and clear()."""
cubes = {1: 1, 2: 8, 3: 27, 4: 64, 5: 125}
print("Original:", cubes)

removed_value = cubes.pop(3)
print("pop(3) returned:", removed_value)
print("After pop:", cubes)

removed_pair = cubes.popitem()
print("popitem() returned:", removed_pair)
print("After popitem:", cubes)

del cubes[2]
print("After del cubes[2]:", cubes)

cubes.clear()
print("After clear():", cubes)
