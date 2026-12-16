"""
Chapter 3, Section 3.11 — Built-in String Methods
Book page 64

String methods can change letter case, search, replace, count and test text.
"""

s = "Hello Python"

print("Lowercase:", s.lower())      # Converts letters to lowercase.
print("Uppercase:", s.upper())      # Converts letters to uppercase.
print("Index of first 'l':", s.find("l"))  # Returns the first matching index.
print("Replace l with p:", s.replace("l", "p"))
print("Count of 'o':", s.count("o"))
print("Length:", len(s))

word = "Hello"
print("Is word alphabetic?", word.isalpha())  # True: letters only.
print("Is word digits?", word.isdigit())      # False: not all digits.

digits = "12345"
print("Are digits numeric text?", digits.isdigit())
