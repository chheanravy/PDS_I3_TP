"""
Chapter 3 — Exercise 2
Find the area of a rectangle.
Formula: area = length × breadth
Run: python ex02_rectangle_area.py
"""

length = float(input("Enter the rectangle's length: "))
breadth = float(input("Enter the rectangle's breadth: "))

if length < 0 or breadth < 0:
    print("Error: Length and breadth cannot be negative.")
else:
    area = length * breadth
    print(f"The area of the rectangle is {area:g} square units.")
