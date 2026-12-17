"""Chapter 4.2.5 — dir() Function (textbook p. 87)."""
import math

# dir() returns names of attributes and functions available in an object.
# The module must be imported before passing it to dir().
math_members = dir(math)
print("Members of the math module:")
print(math_members)
