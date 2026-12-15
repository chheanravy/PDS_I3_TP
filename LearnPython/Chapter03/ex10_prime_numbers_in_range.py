"""
Chapter 3 — Exercise 10
Print all prime numbers in a user-provided range.
Run: python ex10_prime_numbers_in_range.py
"""

import math

lower = int(input("Enter the lower range: "))
upper = int(input("Enter the upper range: "))

if lower > upper:
    print("Error: The lower range must not be greater than the upper range.")
else:
    print(f"Prime numbers between {lower} and {upper}:")

    primes = []

    for number in range(max(2, lower), upper + 1):
        is_prime = True
        limit = math.isqrt(number)

        for divisor in range(2, limit + 1):
            if number % divisor == 0:
                is_prime = False
                break

        if is_prime:
            primes.append(number)

    if primes:
        print(*primes, sep=", ")
    else:
        print("No prime numbers found in this range.")
