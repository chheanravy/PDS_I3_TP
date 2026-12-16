"""
Chapter 3, Sections 3.5–3.7 — Identifiers and Variables
Book pages 42–44

An identifier is a name for a variable or another Python object.
A variable stores a value.
"""

# Valid identifiers can start with a letter or underscore.
student_name = "Ravy"
student_age = 25
_score = 90

# Python is case-sensitive: score and Score are different names.
score = 80
Score = 95

print("Student:", student_name)
print("Age:", student_age)
print("_score:", _score)
print("score:", score)
print("Score:", Score)

# A variable can be assigned a new value. The latest value is kept.
year = 2016
year = 2017
print("Updated year:", year)  # Displays 2017, not 2016.

# One variable can receive the value of another variable.
name1 = "Albert"
name2 = name1
print("name2:", name2)  # Displays Albert.

# A variable can be assigned a value of a different data type.
amount = 50
print("First amount:", amount)
amount = "Fifty"
print("New amount:", amount)

# Examples of invalid identifiers (kept as comments because they cause errors):
# My Name = "Ravy"  # Invalid: spaces are not allowed.
# 3dfig = 10         # Invalid: an identifier cannot start with a digit.
# Your#Name = "A"    # Invalid: # is not allowed in an identifier.
