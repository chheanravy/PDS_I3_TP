"""
Chapter 3 — Exercise 7
Check whether a year is a leap year.
Leap-year rule:
- Divisible by 400, OR
- Divisible by 4 but not by 100.
Run: python ex07_leap_year.py
"""

year = int(input("Enter a year: "))

if year <= 0:
    print("Error: Enter a positive year.")
elif year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")
