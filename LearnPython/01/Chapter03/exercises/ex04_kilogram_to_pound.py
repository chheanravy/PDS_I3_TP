"""
Chapter 3 — Exercise 4
Convert kilograms into pounds.
Conversion: 1 kilogram = 2.20462 pounds
Run: python ex04_kilogram_to_pound.py
"""

KG_TO_POUND = 2.20462

kilograms = float(input("Enter the weight in kilograms: "))

if kilograms < 0:
    print("Error: Weight cannot be negative.")
else:
    pounds = kilograms * KG_TO_POUND
    print(f"{kilograms:.3f} kg = {pounds:.3f} pounds")
