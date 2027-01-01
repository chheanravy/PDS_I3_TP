"""Chapter 4.2.2 — Type Coercion (textbook p. 84)."""
# Type coercion is an implicit conversion performed automatically by Python.
# A float operand causes the integer operand to be converted to float.

minute = 59
print("Explicit conversion:", float(minute) / 60)
print("Automatic coercion:", minute / 60.0)

# Python 3 note: / is true division; // is floor division.
print("Python 3 true division, 59 / 60 =", 59 / 60)
print("Python 3 floor division, 59 // 60 =", 59 // 60)
