"""6.1.6 — Use * to scatter tuple items into separate function arguments."""
def div_mod(a, b):
    return a // b, a % b

values = (10, 3)
print("Tuple:", values)
print("Scattered arguments:", div_mod(*values))
