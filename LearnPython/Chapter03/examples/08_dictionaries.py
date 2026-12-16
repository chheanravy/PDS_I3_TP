"""
Chapter 3, Section 3.8.5 — Dictionaries
Book page 48

A dictionary stores key-value pairs and uses curly braces.
A key is used to access the value associated with it.
"""

dict1 = {
    1: "first line",
    "second": 2
}

# Add a new key-value pair.
dict1[3] = "third line"

print("Dictionary:", dict1)
print("Keys:", list(dict1.keys()))
print("Values:", list(dict1.values()))
print("Value stored under key 1:", dict1[1])

# A dictionary key must be unique. Assigning an existing key updates its value.
dict1[1] = "updated first line"
print("After updating key 1:", dict1)
