"""Chapter 4.2.1 — Type Conversion (textbook pp. 82–83)."""
# int(), float() and str() explicitly convert values between data types.

print("int(5.5) =", int(5.5))          # 5: the decimal part is truncated.
print("int('5') =", int("5"))          # A numeric string becomes integer 5.
print("float(45) =", float(45))        # 45.0
print("float('5') =", float("5"))      # 5.0
print("str(67) =", str(67))            # '67'

# A string and a float cannot be concatenated directly.
version = 2.7
try:
    print("Python version" + version)
except TypeError as error:
    print("Expected TypeError:", error)

# Convert the float to a string before concatenating.
print("Python version" + str(version))
