"""Chapter 4.2.3 — Mathematical Functions (textbook p. 85)."""
import math

# Import the math module before using its functions.
decibel = 10 * math.log10(18.0)
angle = 2.5  # Trigonometric functions use radians.
height = math.sin(angle)
print("10 * log10(18.0) =", decibel)
print("sin(2.5 radians) =", height)

# The book's example: cosine of 45 degrees.
degree = 45
angle_in_radians = degree * 2 * math.pi / 360.0
print("cos(45 degrees) =", math.cos(angle_in_radians))
