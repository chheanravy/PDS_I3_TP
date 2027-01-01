"""
Chapter 3, Section 3.8.2 — String Data Type
Book pages 46–47

A string is text enclosed in single or double quotation marks.
String indexes start at 0. The end index in a slice is excluded.
"""

sample_string = "Hello"

print("Original string:", sample_string)
print("Concatenation:", sample_string + "World")  # Joins two strings.
print("Repetition:", sample_string * 3)            # Repeats the string 3 times.

# Index 1 means the second character because indexing starts at zero.
print("Character at index 1:", sample_string[1])  # e

# [start:end] includes start but excludes end.
print("Characters at indexes 0 and 1:", sample_string[0:2])  # He

word = "HelloWorld"
# [1:8:2] starts at index 1, stops before 8, and takes every second character.
print("Slice [1:8:2]:", word[1:8:2])  # elWr
