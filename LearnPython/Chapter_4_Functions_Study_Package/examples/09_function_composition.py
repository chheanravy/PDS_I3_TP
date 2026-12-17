"""Chapter 4.3 — Composition of Functions (textbook p. 88)."""
import math

angle = 0.5

# Example 1: calculate the inner expression first, then pass it to math.sin().
x = math.sin(angle + math.pi / 4)
print("sin(angle + pi/4) =", x)

# Example 2: calculate math.log(10.0) first, then pass the result to math.exp().
y = math.exp(math.log(10.0))
print("exp(log(10.0)) =", y)
