"""Chapter 4.5 — Parameter Example (textbook p. 92)."""

def print_lines(line):
    """Print the value supplied to the parameter twice."""
    print(line)
    print(line)

# The same function accepts different kinds of values.
print_lines("Hello")
print_lines(17)

import math
print_lines(math.pi)
